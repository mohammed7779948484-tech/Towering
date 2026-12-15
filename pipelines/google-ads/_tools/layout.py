"""Revision paths for the six preparation stages. Live records belong to the campaign."""
from pathlib import Path
import re


def require(condition, message):
    if not condition:
        raise ValueError(message)


ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parents[1]
TEMPLATES = ROOT / "_templates"
CAMPAIGNS = ROOT / "campaigns"


def text(path):
    return path.read_text(encoding="utf-8-sig")


def record(slug):
    require(re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", slug), "use a kebab-case slug")
    require(not re.fullmatch(r"con|prn|aux|nul|com[1-9]|lpt[1-9]", slug), "reserved Windows name")
    return CAMPAIGNS / slug


def revision(folder, name):
    require(re.fullmatch(r"r[0-9]{3,}", name), "use r001, r002, ...")
    target = folder / "revisions" / name
    require(target.is_dir(), f"unknown revision {name}")
    return target


STAGES = (
    "01_brief",
    "02_keyword-research",
    "03_campaign-design",
    "04_ads-and-landing-page",
    "05_review",
    "06_export",
)


def stage_output(rev, number):
    if not 1 <= number <= len(STAGES):
        raise ValueError("expected a revision stage from 1 to 6")
    return rev / STAGES[number - 1] / "output"


def approval_file(rev):
    return stage_output(rev, 5) / "approval.md"
