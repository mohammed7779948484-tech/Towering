"""Revision paths for the six preparation stages. Live records belong to the campaign."""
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
