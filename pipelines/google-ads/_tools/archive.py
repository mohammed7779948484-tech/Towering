"""Local campaign retirement. Never move revisions or import private text into a catalog."""
from datetime import date, datetime, timedelta, timezone
from hashlib import sha256
import re
import shutil
import tempfile
from pathlib import Path

import yaml

from export_editor import frontmatter, write_file
from layout import TEMPLATES, require, revision, text

REASONS = {"scheduled": "انتهاء المدة", "budget": "انتهاء الميزانية", "goal": "تحقق الهدف",
           "retired": "انتهاء الخدمة أو العرض", "replaced": "استبدال الحملة", "other": "سبب آخر"}
OUTCOMES = {"met": "تحقق الهدف", "partial": "تحقق جزئيًا", "missed": "لم يتحقق",
            "inconclusive": "أدلة غير كافية"}
RIYADH = timezone(timedelta(hours=3))


def today():
    return datetime.now(RIYADH).date()


def day(value):
    return date.fromisoformat(str(value))


def cycle_id(number):
    return f"c{number:03d}"


def document(data, body):
    header = yaml.safe_dump(data, sort_keys=False, allow_unicode=True)
    return f"---\n{header}---\n{body.strip()}\n"


def history(folder):
    path = folder / "closure.md"
    if not path.exists():
        return []
    cycles = frontmatter(path)["cycles"]
    require(isinstance(cycles, list) and cycles, "invalid closure history")
    for i, item in enumerate(cycles):
        require(set(item) == {"revision", "start", "end", "reason", "outcome", "archived", "restored"},
                "unexpected closure fields")
        revision(folder, item["revision"])
        require(item["reason"] in REASONS and item["outcome"] in OUTCOMES, "invalid closure codes")
        require(day(item["start"]) <= day(item["end"]) <= day(item["archived"]), "invalid cycle dates")
        if i:
            require(cycles[i-1]["restored"] and day(cycles[i-1]["end"]) < day(item["start"]),
                    "overlap or missing restoration")
        if item["restored"] is not None:
            require(day(item["restored"]) >= day(item["archived"]), "invalid restoration date")
    return cycles


def archived(folder):
    cycles = history(folder)
    return bool(cycles and cycles[-1]["restored"] is None)


def save_history(folder, cycles):
    body = ["# سجل إغلاق الحملة", "", "يُحدّث هذا الملف محليًا مع أوامر الأرشفة والاستعادة.", "",
            "| الدورة | الإصدار | بداية الفترة | نهايتها | سبب الإغلاق | النتيجة | الأرشفة | الاستعادة |",
            "|---|---|---|---|---|---|---|---|"]
    for n, c in enumerate(cycles, 1):
        rev = c["revision"]
        body.append(f"| {cycle_id(n)} | [{rev}](revisions/{rev}/campaign.yaml) | {c['start']} | {c['end']} "
                    f"| {REASONS[c['reason']]} | {OUTCOMES[c['outcome']]} | {c['archived']} | {c['restored'] or '—'} |")
    write_file(folder / "closure.md", document({"cycles": cycles}, "\n".join(body)))


def ledger(folder, rev, end):
    lines = [s.strip() for s in text(folder / "deployment.md").splitlines() if s.strip()]
    require(lines and lines[-1].startswith("|"), "append a final deployment row")
    row = [cell.strip() for cell in lines[-1].strip("|").split("|")]
    require(len(row) == 8 and all(row) and re.fullmatch(r"[0-9]+", row[2]), "incomplete deployment row")
    require(row[3].split()[0] == rev.name, "final deployment revision mismatch")
    state = re.split(r"→|->", row[5])[-1].strip().lower()
    require(state in ("ended", "removed"), "final deployment must be ended or removed")
    stamp = datetime.fromisoformat(row[0])
    require(stamp.utcoffset() is not None and end <= stamp.astimezone(RIYADH).date()
            and stamp <= datetime.now(RIYADH), "check deployment time and time zone")
    return row[2], lines[-1]


def results(folder, data):
    from monitor import amount, fmt, normalize, rows, totals, verify

    require(amount(str(data["budget_sar"])) > 0, "enter the approved budget for the entire period")

    rev = revision(folder, data["revision"])
    start, end, audit_day = (day(data[k]) for k in ("start", "end", "audit"))
    require(start <= end <= audit_day < today(), "expected start <= end <= audit < today")
    cycles = history(folder)
    if cycles:
        require(start > day(cycles[-1]["end"]), "closure overlaps the previous cycle")
    campaign, last_row = ledger(folder, rev, end)
    audit = folder / "post-launch/audits" / audit_day.isoformat()
    summary, digest = verify(audit, rev, campaign)
    lag = re.search(r" · lag ([0-9]+)d · ", summary)
    require(lag and (audit_day - end).days >= int(lag[1]), "allow conversion lag before closing")
    period = [r for r in rows(audit / "daily.csv", campaign, ["date"])
              if start <= day(normalize(r["date"])) <= end]
    require(len(period) == (end - start).days + 1, "export every day of the closure period")
    values = totals(period)
    cac = values["cost"] / values["won"] if values["won"] else None
    facts = [("ميزانية الفترة بالريال", data["budget_sar"]), ("الإنفاق بالريال", fmt(values["cost"])),
             ("الطلبات المؤهلة", fmt(values["qualified"])), ("الصفقات", fmt(values["won"])),
             ("تكلفة الطلب المؤهل", fmt(values["cpql"])), ("تكلفة الصفقة", fmt(cac))]
    evidence = sha256((digest + "\n" + last_row).encode()).hexdigest()
    body = "\n".join(f"- {label} — {value}" for label, value in facts)
    return f"# نتائج الفترة الخاصة\n\n{start} — {end} · {rev.name}\n\n{body}\n\nمرجع التحقق `{evidence}`\n"


def closeout(folder, args):
    from monitor import amount

    number = len(history(folder)) + 1
    target = folder / "post-launch/closures" / cycle_id(number)
    require(not target.exists(), "existing private draft preserved, inspect it before retrying")
    data = dict(revision=args.revision, start=day(args.start), end=day(args.end),
                audit=day(args.audit), budget_sar=str(amount(args.budget)),
                reason="pending", outcome="pending", reviewer="", approved=False)
    report = results(folder, data)
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
        draft = Path(tmp) / "draft"
        write_file(draft / "results.md", report)
        write_file(draft / "closure.md", document(data, text(TEMPLATES / "closure.md")))
        shutil.copyfile(TEMPLATES / "lesson.md", draft / "lesson.md")
        draft.rename(target)
    print(target)


def archive(folder):
    cycles = history(folder)
    draft = folder / "post-launch/closures" / cycle_id(len(cycles) + 1)
    path = draft / "closure.md"
    require(path.is_file(), "prepare a private closeout first")
    data = frontmatter(path)
    require(data["approved"] is True and isinstance(data["reviewer"], str) and data["reviewer"].strip(),
            "owner review required")
    require(data["reason"] in REASONS and data["outcome"] in OUTCOMES, "select reason and outcome")
    body = text(path).split("---", 2)[2]
    require("TODO" not in body, "complete private review")
    for line in text(TEMPLATES / "closure.md").splitlines():
        if line.endswith("TODO"):
            prefix = line[:-4]
            require(any(row.startswith(prefix) and row[len(prefix):].strip() for row in body.splitlines()),
                    "complete every private review section")
    require(text(draft / "results.md") == results(folder, data), "closure evidence changed, refresh review")
    # Restrict shared metadata to validated codes, the revision and dates.
    cycles.append(dict(revision=data["revision"], start=day(data["start"]), end=day(data["end"]),
                       reason=data["reason"], outcome=data["outcome"], archived=today(), restored=None))
    save_history(folder, cycles)


def restore(folder):
    cycles = history(folder)
    require(cycles and cycles[-1]["restored"] is None, "campaign is not archived")
    cycles[-1]["restored"] = today()
    save_history(folder, cycles)
