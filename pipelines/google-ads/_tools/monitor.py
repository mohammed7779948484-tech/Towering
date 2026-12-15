"""Read one dated, single-campaign export. Never write to Google."""
import argparse
import calendar
import csv
from datetime import date, timedelta, datetime, timezone
from decimal import Decimal, InvalidOperation
from hashlib import sha256
from html import escape
from pathlib import Path
import re
import shutil
import sys
import tempfile

import yaml

from layout import TEMPLATES, record, revision, text
from validation import blocks, contains, read_yaml, require, words

ALIASES = {
    "date": ["day", "اليوم", "التاريخ"],
    "campaign_id": ["campaign id", "معرّف الحملة", "معرف الحملة", "رقم تعريف الحملة"],
    "group": ["ad group", "المجموعة الإعلانية"],
    "term": ["search term", "عبارة البحث", "مصطلح البحث"],
    "cost": ["التكلفة", "التكلفة (ر.س.)"],
    "clicks": ["النقرات", "عدد النقرات"],
    "conversions": ["الإحالات الناجحة", "التحويلات"],
    "qualified": ["العملاء المؤهلون"],
    "won": ["الصفقات"],
}
LABELS = {"cost": "الإنفاق بالريال", "clicks": "النقرات", "conversions": "التحويلات",
          "qualified": "الطلبات المؤهلة", "won": "الصفقات", "cpql": "تكلفة الطلب المؤهل"}


def normalize(value):
    return re.sub("[\u200e\u200f\u061c]", "", value).strip().casefold()


def amount(value):
    value = normalize(value).replace("٫", ".").replace("٬", ",")
    require(re.fullmatch(r"(?:\d+|\d{1,3}(?:,\d{3})+)(?:\.\d+)?", value),
            f"unrecognized number {value!r}")
    return Decimal(value.replace(",", ""))


def rows(path, campaign, fields):
    names = {label: key for key, aliases in ALIASES.items() for label in [key, *aliases]}
    data = path.read_bytes()
    content = data.decode("utf-16" if data.startswith((b"\xff\xfe", b"\xfe\xff")) else "utf-8-sig")
    required = {"campaign_id", "cost", "clicks", "conversions", *fields}
    for delimiter in (",", "\t", ";"):
        reader = csv.reader(content.splitlines(), delimiter=delimiter)
        for row in reader:
            headers = [names.get(normalize(v)) for v in row]
            if required.issubset(headers):
                break
        else:
            continue
        break
    else:
        raise ValueError(f"{path.name}: need {sorted(required)}")
    for key in required | {"won", "qualified"}:
        require(headers.count(key) <= 1, f"duplicate {key}")
    for row in reader:
        if not any(row) or normalize(row[0]).startswith(("total:", "الإجمالي:", "المجموع:")):
            continue
        require(len(row) == len(headers), f"{path.name}: wrong column count")
        item = dict(zip(headers, row))
        require(normalize(item["campaign_id"]) == campaign, f"wrong campaign in {path.name}")
        for key in ("cost", "clicks", "conversions", "qualified", "won"):
            value = item.get(key, "")
            if key in ("qualified", "won") and not value.strip():
                item[key] = None
                continue
            item[key] = amount(value)
            if key in ("clicks", "qualified", "won"):
                require(item[key] == int(item[key]), f"{key} must be whole")
        if item["won"] is not None and item["qualified"] is not None:
            require(item["won"] <= item["qualified"], "more wins than qualified leads")
        yield item


def totals(days):
    result = {}
    for key in ("cost", "clicks", "conversions", "qualified", "won"):
        values = [day[key] for day in days]
        result[key] = sum(values) if days and None not in values else None
    result["cpql"] = result["cost"] / result["qualified"] if result["qualified"] else None
    return result


def fmt(number):
    return "—" if number is None else f"{number:,.2f}".removesuffix(".00")


def weekly(ledger, end):
    week = [ledger.get(end - timedelta(days=i)) for i in range(7)]
    return totals(week if None not in week else [])


def screen(config, terms, additions):
    protected = config["protected"]
    groups = {group["id"]: group for group in config["groups"]}
    result = []
    for scope, negative in additions:
        require(scope == "*" or scope in groups, "unknown group for proposed negative")
        hits = [t for t in terms if scope in ("*", t["group"]) and blocks(negative, t["term"])]
        own = [item["text"] for name, group in groups.items() if scope in ("*", name)
               for item in group["keywords"]]
        risky = any(blocks(negative, q) for q in own + protected)
        risky |= any(contains(words(negative), words(p)) for p in protected)
        risky |= any(t["conversions"] or any(contains(words(t["term"]), words(p))
                                              for p in protected) for t in hits)
        result.append((scope, negative, len(hits), sum(t["cost"] for t in hits), risky))
    return result


def dashboard(folder, slug, day, ledger, lag, budget, terms, results):
    end = day - timedelta(days=lag)
    current = weekly(ledger, end)
    prior = weekly(ledger, end - timedelta(days=7))
    table = []
    for key, label in LABELS.items():
        now, before = current[key], prior[key]
        change = f"{(now-before)/before:+.1%}" if before and now is not None else "—"
        table.append(f"<tr><th>{label}</th><td>{fmt(now)}</td><td>{fmt(before)}</td><td>{change}</td></tr>")
    month = [ledger.get(day.replace(day=i)) for i in range(1, day.day + 1)]
    spend = totals(month if None not in month else [])["cost"]
    month_days = calendar.monthrange(day.year, day.month)[1]
    forecast = spend * month_days / day.day if spend is not None else None
    bars = []
    for offset in range(13, -1, -1):
        d = day - timedelta(days=offset)
        bars.append((d, ledger.get(d, {}).get("cost")))
    peak = max((v or 0 for _, v in bars), default=0) or 1
    graph = []
    for i, (d, v) in enumerate(bars):
        height = float((v or 0) / peak) * 96
        x = i * 42 + 8
        color = "#b5c2cd" if v is None else "#db5224" if d > end else "#14385c"
        graph.append(f'<rect x="{x}" y="{105-max(height,2)}" width="28" height="{max(height,2)}" '
                     f'rx="3" fill="{color}"><title>{d} · {fmt(v)}</title></rect>'
                     f'<text x="{x+14}" y="123" text-anchor="middle">{d.day:02}</text>')
    review = "".join(f"<li>{escape(scope)} · {escape(neg)} · {count} · {fmt(cost)} ر.س. · "
                     f"{'تعارض' if risk else 'يتطلب مراجعة'}</li>" for scope, neg, count, cost, risk in results)
    report = text(TEMPLATES / "report.html").format(
        slug=escape(slug), day=day, end=end, lag=lag, graph="".join(graph), table="".join(table),
        yesterday=fmt(ledger[day]["cost"]), spend=fmt(spend), forecast=fmt(forecast), budget=fmt(budget),
        pacing="توقّع أعلى من الخطة" if forecast is not None and forecast > budget else "",
        terms=len(terms), review=review or "<li>لا توجد مقترحات مسجلة</li>")
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=folder, delete=False) as f:
        f.write(report)
    Path(f.name).replace(folder / "report.html")


def analyze(folder, slug, rev, day, campaign, lag, budget):
    require(day < datetime.now(timezone(timedelta(hours=3))).date(), "use a completed Riyadh day")
    require(lag >= 0 and budget > 0 and re.fullmatch("[0-9]+", campaign), "invalid audit options")
    ledger = {}
    for row in rows(folder / "daily.csv", campaign, ["date"]):
        d = date.fromisoformat(normalize(row["date"]))
        require(d <= day and d not in ledger, f"unexpected or duplicate date {d}")
        ledger[d] = row
    require(day in ledger, "missing last complete day")
    terms = list(rows(folder / "terms.csv", campaign, ["term", "group"]))
    config = read_yaml(rev / "campaign.yaml")
    groups = {g["id"] for g in config["groups"]}
    require(all(t["group"] in groups and words(t["term"]) for t in terms), "unmapped group or empty term")
    additions = []
    for line in text(folder / "proposed.txt").splitlines():
        if line.strip():
            scope, negative = line.split("|", 1)
            additions.append((scope.strip(), negative.strip()))
    require(not additions or terms, "no observed terms to simulate")
    results = screen(config, terms, additions)
    dashboard(folder, slug, day, ledger, lag, budget, terms, results)
    require(not any(risk for *_, risk in results), "negative conflict in report")
    note = text(folder / "observation.md").strip()
    require(note and "TODO" not in note, "complete browser observation and reconcile totals")
    return f"Campaign {campaign} · through {day} · lag {lag}d · reviewed {len(terms)} terms"


def audit_fingerprint(folder, rev, campaign, summary):
    identity = [rev.parents[1].name, rev.name, campaign, folder.name, summary]
    digest = sha256("\0".join(identity).encode("utf-8"))
    paths = [rev / "campaign.yaml"]
    paths.extend(folder / name for name in ("daily.csv", "terms.csv", "observation.md",
                                             "proposed.txt", "report.html"))
    for path in paths:
        digest.update(sha256(path.read_bytes()).digest())
    return digest.hexdigest()


def verify(folder, rev, campaign):
    lines = text(folder / "check.md").splitlines()
    require(len(lines) == 3 and lines[0] == "pass", "audit incomplete or failed")
    fingerprint = audit_fingerprint(folder, rev, campaign, lines[1])
    require(lines[2] == f"fingerprint: {fingerprint}", "stale audit or mismatched campaign")
    return lines[1], fingerprint


def main():
    from archive import archived

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("slug")
    parser.add_argument("day", type=date.fromisoformat, help="Last complete account day")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--init", action="store_true")
    mode.add_argument("--verify", action="store_true", help="Check a saved audit without changing it")
    parser.add_argument("--revision")
    parser.add_argument("--campaign-id")
    parser.add_argument("--lag", type=int)
    parser.add_argument("--budget", type=amount, help="Approved monthly SAR plan")
    a = parser.parse_args()
    root = record(a.slug)
    require((root / "CONTEXT.md").is_file(), "unknown campaign")
    require(a.verify or not archived(root), "archived campaign, reconcile and restore before new audits")
    folder = root / "post-launch/audits" / a.day.isoformat()
    if a.init:
        if not folder.exists():
            folder.parent.mkdir(parents=True, exist_ok=True)
            with tempfile.TemporaryDirectory(dir=folder.parent) as temp:
                draft = Path(temp) / "audit"
                draft.mkdir()
                for name in ("daily.csv", "terms.csv", "observation.md"):
                    shutil.copy(TEMPLATES / name, draft)
                (draft / "proposed.txt").touch()
                draft.rename(folder)
        print(folder)
        return
    require(folder.is_dir(), "initialize the audit first")
    if a.verify:
        require(a.revision and a.campaign_id, "provide --revision and --campaign-id")
        require(a.lag is None and a.budget is None, "verification uses the recorded settings")
        summary, _ = verify(folder, revision(root, a.revision), a.campaign_id)
        print(summary)
        return
    check = folder / "check.md"
    check.write_text("fail: incomplete refresh\n", encoding="utf-8")
    (folder / "report.html").unlink(missing_ok=True)
    try:
        require(a.revision and a.campaign_id and a.lag is not None and a.budget,
                "provide --revision --campaign-id --lag --budget")
        rev = revision(root, a.revision)
        summary = analyze(folder, a.slug, rev, a.day, a.campaign_id, a.lag, a.budget)
        summary += f" · {a.revision} · monthly plan {a.budget} SAR"
        fingerprint = audit_fingerprint(folder, rev, a.campaign_id, summary)
    except (OSError, KeyError, ValueError, TypeError, AttributeError, csv.Error, yaml.YAMLError, InvalidOperation) as error:
        check.write_text(f"fail: {error}\n", encoding="utf-8")
        raise
    check.write_text(f"pass\n{summary}\nfingerprint: {fingerprint}\n", encoding="utf-8")
    print(summary, folder / "report.html")


if __name__ == "__main__":
    try:
        main()
    except (OSError, KeyError, ValueError, TypeError, AttributeError, csv.Error, yaml.YAMLError, InvalidOperation) as error:
        sys.exit(str(error))
