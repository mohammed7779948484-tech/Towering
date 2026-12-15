"""File-backed Search workflow. No network, credentials or remote mutations."""
import argparse
import csv
from decimal import InvalidOperation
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
from archive import archive, archived, closeout, restore
from learnings import learn
from layout import ROOT, REPO, CAMPAIGNS, TEMPLATES, STAGES, record, revision, stage_output, text

REVISION_TEMPLATE = TEMPLATES / "revision"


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
        shutil.copytree(REVISION_TEMPLATE, draft / "revisions/r001")
        contents = text(TEMPLATES / "record.md").format(
            slug=folder.name, service=service, path="../../../../" + card.relative_to(REPO).as_posix())
        (draft / "CONTEXT.md").write_text(contents, encoding="utf-8")
        draft.rename(folder)
    print(folder, "r001")


def fork(source):
    numbers = [int(p.name[1:]) for p in source.parent.iterdir()
               if p.is_dir() and re.fullmatch(r"r[0-9]{3,}", p.name)]
    target = source.with_name(f"r{max(numbers) + 1:03d}")
    with tempfile.TemporaryDirectory(dir=source.parent) as temp:
        output = Path(temp) / "revision"
        output.mkdir()
        shutil.copyfile(source / "campaign.yaml", output / "campaign.yaml")
        # Carry over the working artifacts only. Checks and releases belong to their original revision.
        for number in range(1, 6):
            origin = REVISION_TEMPLATE if number == 5 else source
            shutil.copytree(stage_output(origin, number), stage_output(output, number),
                            ignore=shutil.ignore_patterns("check.md"))
        output.rename(target)
    print(target)


def required_outputs(number):
    files = [f for f in sorted(stage_output(REVISION_TEMPLATE, number).iterdir())
             if f.is_file() and not f.name.startswith(".") and f.name != "approval.md"]
    require(files, f"missing output templates for {STAGES[number - 1]}")
    return files


def digest(rev, step):
    folder = rev.parents[1]
    meta = folder / "CONTEXT.md"
    service = re.search(r"^service: (\S+)$", text(meta), re.M)
    require(service, "service ID missing")
    paths = [meta, service_file(service[1]), REPO / "company/website-claims.md",
             REPO / "company/contact-and-channels.md"]
    for number in range(1, step + 1):
        paths.extend(stage_output(rev, number) / f.name for f in required_outputs(number))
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
        check = stage_output(rev, number) / "check.md"
        require(check.is_file(), f"pending {stage}")
        lines = text(check).splitlines()
        require(lines and lines[0] == "pass", f"{stage} {lines[0] if lines else 'empty check'}")
        require(f"fingerprint: {digest(rev, number)}" in lines, f"stale {stage}")
    return digest(rev, end)


def validate(rev, number):
    folder = stage_output(rev, number)
    status(rev, number - 1)
    for template in required_outputs(number):
        data = text(folder / template.name).strip()
        require(data and "TODO" not in data and data != text(template).strip(),
                f"complete {template.name}")
    if number == 2:
        research(folder)
    if number in (3, 4):
        print(validate_build(rev, include_copy=number == 4))
    if number == 5:
        review = text(folder / "review.md")
        for item in text(stage_output(REVISION_TEMPLATE, number) / "review.md").splitlines():
            if item.startswith("- [ ]"):
                require(item.replace("[ ]", "[x]") in review.splitlines(), f"pending {item}")
    return digest(rev, number)


def check(rev, number, verdict):
    target = stage_output(rev, number) / "check.md"
    require(target.parent.is_dir(), f"missing output directory for {STAGES[number - 1]}")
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
    close = commands.add_parser("closeout", help="Prepare a private review for the final deployed revision")
    close.add_argument("slug")
    close.add_argument("revision")
    for field in ("start", "end", "audit", "budget"):
        close.add_argument("--" + field, required=True)
    for action in ("archive", "restore", "learn"):
        sub = commands.add_parser(action)
        sub.add_argument("slug")
        if action == "learn":
            sub.add_argument("cycle", help="Approved closure cycle such as c001")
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
    require((folder / "CONTEXT.md").is_file(), "unknown campaign")
    if args.action in ("restore", "learn"):
        if args.action == "restore":
            restore(folder)
            print("Restored locally. Account delivery remains unverified.")
        else:
            learn(folder, args.cycle)
        return build_catalog(ROOT, status)
    if archived(folder):
        if args.action == "status":
            revision(folder, args.revision)
            print("Archived locally. Read closure.md. Restore before resuming work.")
            return
        raise ValueError("archived campaign, restore before resuming work")
    if args.action == "archive":
        archive(folder)
        print("Archived locally.", folder / "closure.md")
        return build_catalog(ROOT, status)
    if args.action == "closeout":
        return closeout(folder, args)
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
        path = stage_output(rev, 6) / "campaign-preview.md"
        write_file(path, preview(read_yaml(rev / "campaign.yaml")))
        build_catalog(ROOT, status)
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
    except (ValueError, OSError, KeyError, TypeError, AttributeError, yaml.YAMLError, csv.Error, InvalidOperation) as error:
        sys.exit(str(error))
