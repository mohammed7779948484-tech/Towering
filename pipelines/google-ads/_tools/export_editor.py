"""Prepare a local, reviewable handoff from the exact approved Search build."""
import csv
from datetime import date
from hashlib import sha256
from io import StringIO
from pathlib import Path
import tempfile

import yaml

from layout import approval_file, stage_output
from validation import read_yaml, require


def frontmatter(path):
    content = path.read_text(encoding="utf-8-sig")
    start, header, _ = content.split("---", 2)
    require(not start.strip(), f"missing frontmatter in {path.name}")
    data = yaml.safe_load(header)
    require(isinstance(data, dict), f"invalid frontmatter in {path.name}")
    return data


def approval(rev, fingerprint):
    data = frontmatter(approval_file(rev))
    require(data.get("decision") == "approved", "pending or rejected approval")
    require(data.get("fingerprint") == fingerprint, "stale approval")
    for field in ("reviewer", "evidence"):
        require(isinstance(data.get(field), str) and data[field].strip(), f"missing {field}")
    date.fromisoformat(str(data.get("date")))


def preview(c):
    def show(value):
        return "بانتظار التحديد" if value is None or value == "" else str(value)

    def flag(value):
        return "مفعّل" if value else "غير مفعّل"

    lines = [f"# معاينة الحملة — {show(c['name'])}", "",
             "نسخة للمراجعة فقط. تحقق من قرار الاعتماد وحالة الحساب بشكل مستقل.", "",
             f"- المنطقة واللغات — {c['location']} · {', '.join(c['languages'])}",
             f"- الشبكة — {c['network']} · الاستهداف — {c['geo']} · AI Max — {flag(c['ai_max'])}",
             f"- الجدول — {show(c['schedule'])} · {c['timezone']}",
             f"- الميزانية اليومية — {show(c['daily_budget'])} {c['currency']}",
             f"- الخطة الشهرية — {show(c['monthly_limit'])} {c['currency']}",
             f"- المزايدة — {c['bidding']} · سقف النقرة — {show(c['max_cpc'])}",
             f"- الهدف الأساسي — {c['primary_goal']}",
             f"- الأهداف الثانوية — {', '.join(c['secondary_goals'])}",
             f"- أصل الاتصال — {flag(c['call_asset']['enabled'])} · أصل الرسائل — {flag(c['message_asset'])}",
             f"- استبعادات الحملة — {', '.join(c['negatives']) or 'لا توجد'}",
             f"- وسائل الشرح — {', '.join(c['callouts']) or '—'}"]
    for link in c["sitelinks"]:
        lines.append(f"- {link['text']} — {link['url']}")
    for group in c["groups"]:
        lines.extend(["", f"## {group['id']}", "", group["url"], "", "### الكلمات", ""])
        lines.extend(f"- {k['text']} ({k['match']})" for k in group["keywords"])
        lines.extend(["", "### الاستبعادات", "", *[f"- {v}" for v in group["negatives"]], "",
                      "### العناوين", "", *[f"- {v}" for v in group["headlines"]], "",
                      "### الأوصاف", "", *[f"- {v}" for v in group["descriptions"]]])
    return "\n".join(lines) + "\n"


def table(columns, rows):
    output = StringIO(newline="")
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(columns)
    for row in rows:
        require(all(not str(cell).lstrip().startswith(("=", "+", "-", "@")) for cell in row),
                "review spreadsheet formula prefix before export")
        writer.writerow(row)
    return output.getvalue()


def editor_files(c):
    name = c["name"]
    groups, keywords, ads = [], [], []
    for group in c["groups"]:
        key = [name, group["id"]]
        groups.append([*key, "Paused"])
        for item in group["keywords"]:
            keywords.append([*key, item["text"], item["match"].title(), "Paused"])
        titles = group["headlines"]
        descriptions = group["descriptions"]
        ads.append([*key, "Responsive search ad", group["url"], "Paused",
                    *titles, *([""] * (15 - len(titles))),
                    *descriptions, *([""] * (4 - len(descriptions)))])
    key = ["Campaign", "Ad group"]
    return {
        "editor/01-campaign.csv": table(
            ["Campaign", "Campaign type", "Networks", "Budget", "Campaign status"],
            [[name, "Search", "Google Search", c["daily_budget"], "Paused"]]),
        "editor/02-groups.csv": table([*key, "Ad group status"], groups),
        "editor/03-keywords.csv": table([*key, "Keyword", "Match type", "Status"], keywords),
        "editor/04-ads.csv": table(
            [*key, "Ad type", "Final URL", "Status", *[f"Headline {i}" for i in range(1, 16)],
             *[f"Description {i}" for i in range(1, 5)]], ads),
    }


def package(rev, fingerprint):
    approval(rev, fingerprint)
    c = read_yaml(rev / "campaign.yaml")
    files = editor_files(c)
    files["campaign-preview.md"] = preview(c)
    files["release.md"] = (
        f"# Local handoff · {rev.parents[1].name} / {rev.name}\n\n"
        f"Reviewed fingerprint · {fingerprint}\n\n"
        f"Search campaign, {len(c['groups'])} ad groups and one RSA per group. "
        "CSV rows are paused. Use Chrome or the optional Editor flow once. "
        "Check for existing entities before import. Match the actual account and revision.\n\n"
        "## Reconcile in Google Ads\n\n"
        "- Location, presence option, language, schedule, partners, Display and AI Max\n"
        "- Bid strategy and cap, currency, daily budget, monthly plan and primary goals\n"
        "- Campaign and group negatives with scope and match type from campaign.yaml\n"
        "- Sitelinks, callouts, call and message eligibility, hours and final redirects\n"
        "- Check the paused state of every child entity before a separate activation decision\n\n"
        "Record observed settings and outstanding exceptions in the private deployment ledger.\n")
    return files


def write_file(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", dir=path.parent, encoding="utf-8", delete=False) as out:
        out.write(content)
    Path(out.name).replace(path)


def release(rev, fingerprint, verify=False):
    folder = stage_output(rev, 6)
    check = folder / "check.md"
    if not verify:
        write_file(check, "fail: incomplete export\n")
    try:
        files = package(rev, fingerprint)
        for name, content in files.items():
            path = folder / name
            if not verify:
                write_file(path, content)
            require(path.read_text(encoding="utf-8") == content, f"stale export: {name}")
        require(set((folder / "editor").glob("*.csv")) == {folder / n for n in files if n.endswith(".csv")},
                "unexpected Editor CSV")
        decision = approval_file(rev).read_text(encoding="utf-8")
        receipt = f"pass\nfingerprint: {fingerprint}\napproval: {sha256(decision.encode()).hexdigest()}\n"
        if verify:
            require(check.read_text(encoding="utf-8") == receipt, "missing or stale export check")
        else:
            write_file(check, receipt)
    except (OSError, ValueError, TypeError, KeyError, yaml.YAMLError) as error:
        if not verify:
            write_file(check, f"fail: {error}\n")
        raise
    return folder
