"""File-backed Search workflow. No network, credentials or remote mutations."""
import argparse
from hashlib import sha256
from pathlib import Path
import re
import shutil
import sys
import tempfile

import yaml

from validation import require, research, validate_build, read_yaml
from export_editor import approval, preview, release, write_file
from index import build_catalog

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parents[1]
TEMPLATES = ROOT / "_templates"
STAGES = sorted(p for p in (TEMPLATES / "revision").glob("[0-9][0-9]_*") if p.is_dir())
CAMPAIGNS = ROOT / "campaigns"


def text(path):
    return path.read_text(encoding="utf-8-sig")


def record(slug):
    require(re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", slug), "use a kebab-case slug")
    require(not re.fullmatch(r"con|prn|aux|nul|com[1-9]|lpt[1-9]", slug), "reserved Windows name")
    return CAMPAIGNS / slug


def service_file(service):
    require(re.fullmatch(r"(MNT|GC)-\d{2}", service), "use a service ID")
    for card in (REPO / "services").glob("*/*.md"):
        sections = text(card).split("---", 2)
        if len(sections) != 3 or sections[0].strip():
            continue
        header = sections[1]
        if re.search(rf"^id: {service}$", header, re.M):
            require(re.search(r"^status: active$", header, re.M), "service needs review")
            return card
    raise ValueError("unknown service ID")


def create(folder, service):
    card = service_file(service)
    CAMPAIGNS.mkdir(exist_ok=True)
    require(not folder.exists(), "campaign exists")
    with tempfile.TemporaryDirectory(dir=CAMPAIGNS) as tmp:
        draft = Path(tmp) / "new"
        shutil.copytree(TEMPLATES / "revision", draft / "revisions/r001")
        contents = text(TEMPLATES / "record.md").format(
            slug=folder.name, service=service, path="../../../../" + card.relative_to(REPO).as_posix())
        (draft / "CONTEXT.md").write_text(contents, encoding="utf-8")
        draft.rename(folder)
    print(folder, "r001")


def revision(folder, name):
    require(re.fullmatch(r"r[0-9]{3,}", name), "use r001, r002, ...")
    target = folder / "revisions" / name
    require(target.is_dir(), f"unknown revision {name}")
    return target


def fork(source):
    numbers = [int(p.name[1:]) for p in source.parent.iterdir()
               if p.is_dir() and re.fullmatch(r"r[0-9]{3,}", p.name)]
    target = source.with_name(f"r{max(numbers) + 1:03d}")
    with tempfile.TemporaryDirectory(dir=source.parent) as temp:
        output = Path(temp) / "revision"
        output.mkdir()
        shutil.copyfile(source / "campaign.yaml", output / "campaign.yaml")
        for stage in STAGES:
            template = stage if stage.name.startswith("05") else source / stage.name
            shutil.copytree(template, output / stage.name, ignore=shutil.ignore_patterns("check.md"))
        output.rename(target)
    print(target)


def digest(rev, step):
    folder = rev.parents[1]
    meta = folder / "CONTEXT.md"
    service = re.search(r"^service: (\S+)$", text(meta), re.M)
    require(service, "service ID missing")
    paths = [meta, service_file(service[1]), REPO / "company/website-claims.md",
             REPO / "company/contact-and-channels.md"]
    for stage in STAGES[:step]:
        paths.extend(rev / stage.name / f.name for f in sorted(stage.iterdir())
                     if f.is_file() and not f.name.startswith(".") and f.name != "approval.md")
    checksum = sha256()
    if step == 3:
        design = read_yaml(rev / "campaign.yaml")
        for key in ("call_asset", "message_asset", "sitelinks", "callouts"):
            design.pop(key, None)
        for group in design["groups"]:
            group.pop("headlines", None)
            group.pop("descriptions", None)
        checksum.update(yaml.safe_dump(design, sort_keys=True).encode())
    if step >= 4:
        paths.append(rev / "campaign.yaml")
    for path in paths:
        checksum.update(path.relative_to(REPO).as_posix().encode() + b"\0")
        checksum.update(text(path).encode() + b"\0")
    return checksum.hexdigest()


def status(rev, end=5):
    for number, stage in enumerate(STAGES[:end], 1):
        check = rev / stage.name / "check.md"
        require(check.is_file(), f"pending {stage.name}")
        lines = text(check).splitlines()
        require(lines and lines[0] == "pass", f"{stage.name} {lines[0] if lines else 'empty check'}")
        require(f"fingerprint: {digest(rev, number)}" in lines, f"stale {stage.name}")
    return digest(rev, end)


def validate(rev, number):
    stage = STAGES[number - 1]
    folder = rev / stage.name
    status(rev, number - 1)
    for template in stage.iterdir():
        if not template.is_file() or template.name.startswith(".") or template.name == "approval.md":
            continue
        data = text(folder / template.name).strip()
        require(data and "TODO" not in data and data != text(template).strip(),
                f"complete {template.name}")
    if number == 2:
        research(folder)
    if number in (3, 4):
        print(validate_build(rev, include_copy=number == 4))
    if number == 5:
        review = text(folder / "review.md")
        for item in text(stage / "review.md").splitlines():
            if item.startswith("- [ ]"):
                require(item.replace("[ ]", "[x]") in review.splitlines(), f"pending {item}")
    return digest(rev, number)


def check(rev, number, verdict):
    target = rev / STAGES[number - 1].name / "check.md"
    try:
        fingerprint = validate(rev, number)
        require(verdict.strip() and "\n" not in verdict and "\r" not in verdict,
                "supply a single-line review note")
        output = f"pass\nfingerprint: {fingerprint}\nReview: {verdict}\n"
    except (ValueError, OSError, KeyError, TypeError, AttributeError, yaml.YAMLError) as error:
        target.write_text(f"fail: {error}\n", encoding="utf-8")
        raise
    target.write_text(output, encoding="utf-8")
    print(output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("index")
    for action in ("new", "revise", "status", "check", "preview", "export", "verify-export"):
        sub = commands.add_parser(action)
        sub.add_argument("slug")
        sub.add_argument("service" if action == "new" else "revision")
        if action == "check":
            sub.add_argument("stage", type=int, choices=range(1, 6))
            sub.add_argument("--review", required=True, help="Evidence of the completed stage check")
    args = parser.parse_args()
    if args.action == "index":
        return build_catalog(ROOT, status)
    folder = record(args.slug)
    if args.action == "new":
        create(folder, args.service)
        return build_catalog(ROOT, status)
    rev = revision(folder, args.revision)
    if args.action == "revise":
        fork(rev)
        return build_catalog(ROOT, status)
    if args.action == "check":
        try:
            check(rev, args.stage, args.review)
        finally:
            build_catalog(ROOT, status)
        return
    if args.action == "preview":
        path = rev / "06_export/campaign-preview.md"
        write_file(path, preview(read_yaml(rev / "campaign.yaml")))
        print(path)
        return
    fingerprint = status(rev)
    validate_build(rev)
    if args.action == "status":
        print("Review passed.", fingerprint)
        approval(rev, fingerprint)
        print("Local approval recorded. Verify export and browser authorization separately.")
        return
    try:
        print(release(rev, fingerprint, verify=args.action == "verify-export"))
    finally:
        if args.action == "export":
            build_catalog(ROOT, status)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, KeyError, TypeError, AttributeError, yaml.YAMLError) as error:
        sys.exit(str(error))
