"""Exercise the draft gates and private reporting in an isolated copy."""
import csv
from datetime import date, timedelta
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

import yaml

from ads import REPO, ROOT
from validation import blocks


class WorkflowTest(unittest.TestCase):
    def setUp(self):
        space = tempfile.TemporaryDirectory()
        self.addCleanup(space.cleanup)
        self.base = Path(space.name)
        for folder in ("services", "company"):
            shutil.copytree(REPO / folder, self.base / folder)
        self.root = self.base / "pipelines/google-ads"
        for folder in ("_tools", "_templates"):
            shutil.copytree(ROOT / folder, self.root / folder)
        for name in ("_archive", "learnings"):
            (self.root / name).mkdir()
            shutil.copy(ROOT / name / "CONTEXT.md", self.root / name)
        self.record = self.root / "campaigns/demo"
        self.rev = self.record / "revisions/r001"
        self.command("ads", "new", "demo", "MNT-06")
        self.command("ads", "new", "demo", "MNT-06", success=False)
        path = self.rev / "campaign.yaml"
        config = yaml.safe_load(path.read_text(encoding="utf-8"))
        config.update(name="test", location="الرياض", schedule="09-17", daily_budget=10,
                      monthly_limit=304, allowable_cac=400, qualified_rate=0.15, close_rate=0.3,
                      max_cpc=18, primary_goal="accepted_enquiry", protected=["سعر جلي الرخام"])
        config["groups"][0].update(id="marble", url="https://towering.sa/marble/",
                                   keywords=[dict(text="جلي رخام", match="exact")],
                                   headlines=["الأول", "الثاني", "الثالث"], descriptions=["وصف أ", "وصف ب"])
        path.write_text(yaml.safe_dump(config, allow_unicode=True), encoding="utf-8")

    def command(self, script, *args, success=True):
        result = subprocess.run([sys.executable, "-X", "utf8", str(self.root / "_tools" / (script + ".py")),
                                 *args], capture_output=True, encoding="utf-8")
        self.assertEqual(result.returncode == 0, success, result.stderr + result.stdout)
        return result.stdout + result.stderr

    def check_inputs(self, first, last, day=None):
        """Walk the actual paths that the agent sees, including generated artifacts."""
        for number in range(first, last + 1):
            contract, = (ROOT / "stages").glob(f"{number:02}_*/CONTEXT.md")
            inputs = contract.read_text(encoding="utf-8").split("## Inputs")[1].split("## Process")[0]
            paths = re.findall(r"`(\.\./\.\./campaigns/[^ `]+)`", inputs)
            self.assertTrue(paths, contract)
            for path in paths:
                relative = path.removeprefix("../../campaigns/")
                resolved = self.root / "campaigns" / relative.format(slug="demo", rev="r001", day=day)
                self.assertTrue(resolved.is_file(), f"{contract.name} expects {resolved}")

    def test_output_layout_and_isolation(self):
        contracts = sorted((ROOT / "stages").glob("0[1-6]_*/CONTEXT.md"))
        self.assertEqual(len(contracts), 6)
        for contract in contracts:
            name = contract.parent.name
            section = contract.read_text(encoding="utf-8").split("## Outputs")[1].split("## Check")[0]
            self.assertIn("../../campaigns/{slug}/revisions/{rev}/" + name + "/output/", section)
            self.assertFalse((contract.parent / "output").exists())
            if name != "06_export":
                self.assertEqual([p.name for p in (self.rev / name).iterdir()], ["output"])
        self.command("ads", "new", "second", "MNT-06")
        self.command("ads", "preview", "demo", "r001")
        other = self.root / "campaigns/second/revisions/r001"
        self.assertFalse((other / "06_export").exists())
        self.assertTrue((self.rev / "06_export/output/campaign-preview.md").is_file())
        catalog = (self.root / "campaigns/_index.md").read_text(encoding="utf-8")
        self.assertIn("demo/revisions/r001/06_export/output/", catalog)
        self.assertNotIn("second/revisions/r001/06_export/output/", catalog)
        for link in re.findall(r"\]\(([^)]+)\)", catalog):
            self.assertTrue((self.root / "campaigns" / link).exists(), link)
        self.command("ads", "check", "demo", "r001", "1", "--review", "test", success=False)
        self.assertTrue((self.rev / "01_brief/output/check.md").read_text(encoding="utf-8").startswith("fail:"))
        self.assertFalse(list(other.rglob("check.md")))

    def test_release_and_invalidation(self):
        self.command("ads", "check", "demo", "r001", "1", "--review", "test", success=False)
        for path in self.rev.glob("*/output/*.md"):
            content = path.read_text(encoding="utf-8").replace("TODO", "reviewed").replace("[ ]", "[x]")
            path.write_text(content, encoding="utf-8")
        with (self.rev / "02_keyword-research/output/keywords.csv").open("a", encoding="utf-8") as stream:
            stream.write("marble,جلي رخام,exact,buy,seed,2026-01-01,Riyadh,,,,keep,fit\n")
        for stage in range(1, 6):
            self.command("ads", "check", "demo", "r001", str(stage), "--review", "test")
        self.command("ads", "preview", "demo", "r001")
        output = self.rev / "06_export/output"
        self.assertFalse((output / "editor").exists())
        self.assertIn("pending", self.command("ads", "status", "demo", "r001", success=False))
        self.command("ads", "export", "demo", "r001", success=False)
        fingerprint = (self.rev / "05_review/output/check.md").read_text(encoding="utf-8").splitlines()[1].split()[1]
        decision = self.rev / "05_review/output/approval.md"
        for token in ("stale", fingerprint):
            header = dict(decision="approved", reviewer="owner-test", date="2024-10-15",
                          evidence="sample", fingerprint=token)
            decision.write_text("---\n" + yaml.safe_dump(header) + "---\n# Approval\n", encoding="utf-8")
            self.command("ads", "export", "demo", "r001", success=token == fingerprint)
        self.command("ads", "status", "demo", "r001")
        self.command("ads", "verify-export", "demo", "r001")
        evidence = self.rev / "02_keyword-research/output/competitors.md"
        original = evidence.read_bytes()
        evidence.write_bytes(original + b"updated evidence")
        self.assertIn("stale 02", self.command("ads", "verify-export", "demo", "r001", success=False))
        evidence.write_bytes(original)
        self.command("ads", "verify-export", "demo", "r001")
        self.assertEqual(len(list((output / "editor").glob("*.csv"))), 4)
        self.assertIn("export verified", (self.root / "campaigns/_index.md").read_text(encoding="utf-8"))
        for path in (output / "editor").glob("*.csv"):
            with path.open(encoding="utf-8") as stream:
                row, = csv.DictReader(stream)
            self.assertIn("Paused", row.values())
            if path.name == "04-ads.csv":
                self.assertEqual(row["Description 1"], "وصف أ")
                self.assertEqual(row["Headline 3"], "الثالث")
        (output / "editor/03-keywords.csv").write_text("changed", encoding="utf-8")
        self.assertIn("stale export", self.command("ads", "verify-export", "demo", "r001", success=False))
        self.command("ads", "export", "demo", "r001")
        shutil.copy(ROOT / "_templates/deployment.md", self.record)
        self.check_inputs(1, 7)
        self.command("ads", "revise", "demo", "r001")
        self.assertFalse(list((self.record / "revisions/r002").rglob("check.md")))
        catalog = (self.root / "campaigns/_index.md").read_text(encoding="utf-8")
        self.assertIn("[r002]", catalog)
        self.assertIn("[r001]", catalog)
        self.command(*self.closing_audit())
        self.complete_review("c001")
        self.command("ads", "archive", "demo")
        self.command("ads", "restore", "demo")
        self.command("ads", "verify-export", "demo", "r001")
        self.assertEqual(catalog, (self.root / "campaigns/_index.md").read_text(encoding="utf-8"))
        new = self.record / "revisions/r002"
        self.assertFalse((new / "06_export").exists())
        self.assertIn("decision: pending", (new / "05_review/output/approval.md").read_text(encoding="utf-8"))
        self.assertEqual((new / "campaign.yaml").read_bytes(), (self.rev / "campaign.yaml").read_bytes())
        draft = self.record / "revisions/r002/03_campaign-design/output/plan.md"
        draft.write_text("pending alternative", encoding="utf-8")
        self.command("ads", "revise", "demo", "r001")
        self.assertEqual(draft.read_text(encoding="utf-8"), "pending alternative")
        self.assertEqual((self.record / "revisions/r003/03_campaign-design/output/plan.md").read_bytes(),
                         (self.rev / "03_campaign-design/output/plan.md").read_bytes())
        build = self.rev / "campaign.yaml"
        build.write_text(build.read_text(encoding="utf-8").replace("max_cpc: 18", "max_cpc: 19"), encoding="utf-8")
        self.assertIn("stale 03", self.command("ads", "status", "demo", "r001", success=False))
        self.assertIn("CPC", self.command("ads", "check", "demo", "r001", "3", "--review", "test", success=False))

    def test_copy_only_edit(self):
        from ads import digest
        import ads
        original_repo = ads.REPO
        self.addCleanup(setattr, ads, "REPO", original_repo)
        ads.REPO = self.base
        design, copy = digest(self.rev, 3), digest(self.rev, 4)
        path = self.rev / "campaign.yaml"
        path.write_text(path.read_text(encoding="utf-8").replace("الأول", "بديل"), encoding="utf-8")
        self.assertEqual(design, digest(self.rev, 3))
        self.assertNotEqual(copy, digest(self.rev, 4))

    def test_portfolio(self):
        groups = self.root / "campaign-groups"
        groups.mkdir()
        (groups / "test-group.md").write_text("---\nmembers: [demo, second]\n---\n", encoding="utf-8")
        self.assertIn("unknown member", self.command("ads", "index", success=False))
        self.command("ads", "new", "second", "MNT-06")
        self.assertEqual((self.root / "campaigns/_index.md").read_text(encoding="utf-8").count("[test-group]"), 2)

    def closing_audit(self, state="ended", start=1, end=3, audit=4):
        iso = lambda d: f"2024-10-{d:02d}"
        self.command("monitor", "demo", iso(audit), "--init")
        folder = self.record / "post-launch/audits" / iso(audit)
        rows = "date,campaign_id,cost,clicks,conversions,qualified,won\n"
        for d in range(start, audit + 1):
            rows += f"{iso(d)},123456789,10,5,2,1,{int(d == start)}\n"
        (folder / "daily.csv").write_text(rows, encoding="utf-8")
        (folder / "observation.md").write_text("private observation", encoding="utf-8")
        self.command("monitor", "demo", iso(audit), "--revision", "r001", "--lag", "1",
                     "--budget", "300", "--campaign-id", "123456789")
        row = (f"| {iso(audit)}T12:00:00+03:00 | 987654321 | 123456789 | r001 fp | owner | "
               f"enabled → {state} | stopped | private account note |\n")
        with (self.record / "deployment.md").open("a", encoding="utf-8") as ledger:
            ledger.write(row)
        return ["ads", "closeout", "demo", "r001", "--start", iso(start), "--end", iso(end),
                "--audit", iso(audit), "--budget", "999.33"]

    def complete_review(self, cycle):
        folder = self.record / "post-launch/closures" / cycle
        path = folder / "closure.md"
        s = path.read_text(encoding="utf-8")
        s = s.replace("reason: pending", "reason: scheduled").replace("outcome: pending", "outcome: met")
        s = s.replace("reviewer: ''", "reviewer: PrivateReviewer").replace("approved: false", "approved: true")
        path.write_text(s.replace("TODO", "private review results"), encoding="utf-8")
        return folder

    def test_closure_requires_coverage_and_matching_ledger(self):
        args = self.closing_audit(start=2)
        bad = args.copy()
        bad[bad.index("--start") + 1] = "2024-10-01"
        self.assertIn("every day", self.command(*bad, success=False))
        self.command(*args)
        self.complete_review("c001")
        ledger = self.record / "deployment.md"
        row = ledger.read_text(encoding="utf-8")
        for old, new, message in [("123456789", "111111111", "mismatched"),
                                  ("ended", "enabled", "ended or removed"),
                                  ("987654321", "999999999", "evidence changed")]:
            ledger.write_text(row.replace(old, new), encoding="utf-8")
            self.assertIn(message, self.command("ads", "archive", "demo", success=False))
        self.assertFalse((self.record / "closure.md").exists())

    def test_closure_controls(self):
        self.command("ads", "archive", "demo", success=False)
        for state in ("paused", "enabled", "unknown"):
            self.assertIn("ended or removed", self.command(*self.closing_audit(state), success=False))
        args = self.closing_audit()
        self.assertIn("conversion lag", self.command(*self.closing_audit(end=4), success=False))
        self.command(*args)
        self.assertIn("preserved", self.command(*args, success=False))
        self.assertIn("owner review", self.command("ads", "archive", "demo", success=False))
        private = self.complete_review("c001")
        self.assertIn("تكلفة الصفقة — 30", (private / "results.md").read_text(encoding="utf-8"))
        (self.record / "post-launch/audits/2024-10-04/observation.md").write_text("changed", encoding="utf-8")
        self.assertIn("stale audit", self.command("ads", "archive", "demo", success=False))
        self.assertFalse((self.record / "closure.md").exists())

    def test_archive_restore_and_lessons(self):
        self.command(*self.closing_audit())
        private = self.complete_review("c001")
        self.command("ads", "revise", "demo", "r001")
        before = {p: p.read_bytes() for p in (self.record / "revisions").rglob("*") if p.is_file()}
        self.command("ads", "archive", "demo")
        catalog = self.root / "campaigns/_index.md"
        archive = self.root / "_archive/_index.md"
        self.assertNotIn("[demo]", catalog.read_text(encoding="utf-8"))
        self.assertIn("[r001]", archive.read_text(encoding="utf-8"))
        self.assertIn("Archived", self.command("ads", "status", "demo", "r002"))
        self.command("ads", "archive", "demo", success=False)
        for action in ("preview", "revise", "export", "verify-export"):
            self.assertIn("archived", self.command("ads", action, "demo", "r001", success=False))
        self.command("monitor", "demo", "2024-10-05", "--init", success=False)
        self.command("monitor", "demo", "2024-10-04", "--verify", "--campaign-id", "123456789",
                     "--revision", "r001")
        learn = ("ads", "learn", "demo", "c001")
        self.command(*learn, success=False)
        entry = dict(topic="keywords", approved_for_sharing=True, finding="123456789", scope="local",
                     evidence="test only", next_test="example")
        for value, valid in [("123456789", False), ("example insight", True)]:
            entry["finding"] = value
            (private / "lesson.md").write_text("---\n" + yaml.safe_dump(entry) +
                                                "---\nprivate review results", encoding="utf-8")
            self.command(*learn, success=valid)
        self.command(*learn, success=False)
        for path in [catalog, archive, self.record / "closure.md", self.root / "learnings/_index.md", self.root / "learnings/demo-c001.md"]:
            data = path.read_text(encoding="utf-8")
            for value in ("123456789", "987654321", "private", "PrivateReviewer", "999.33"):
                self.assertNotIn(value, data.replace("private ledger", "ledger"))
            for link in re.findall(r"\]\(([^)]+)\)", data):
                self.assertTrue((path.parent / link).exists(), link)
        self.command("ads", "restore", "demo")
        self.command("ads", "restore", "demo", success=False)
        self.assertIn("[demo]", catalog.read_text(encoding="utf-8"))
        self.assertNotIn("[demo]", archive.read_text(encoding="utf-8"))
        self.assertIn("demo-c001.md", (self.root / "learnings/_index.md").read_text(encoding="utf-8"))
        self.assertEqual(before, {p: p.read_bytes() for p in (self.record / "revisions").rglob("*") if p.is_file()})
        self.command(*self.closing_audit(), success=False)
        self.command(*self.closing_audit("removed", 5, 7, 8))
        self.complete_review("c002")
        self.command("ads", "archive", "demo")
        self.assertIn("c002", archive.read_text(encoding="utf-8"))
        self.assertIn("c001", (self.record / "closure.md").read_text(encoding="utf-8"))

    def test_localized_audit(self):
        day = "2024-10-15"
        self.command("monitor", "demo", day, "--init")
        audit = self.record / "post-launch/audits" / day
        dates = [date(2024, 10, 1) + timedelta(days=i) for i in range(15)]
        daily = "اليوم,معرّف الحملة,التكلفة,النقرات,الإحالات الناجحة,العملاء المؤهلون,الصفقات\n"
        for i, d in enumerate(dates):
            daily += f"{d},123,{10 if i < 7 else 5},٣,١,١,٠\n"
        (audit / "daily.csv").write_text(daily, encoding="utf-16")
        (audit / "observation.md").write_text("reviewed", encoding="utf-8")
        (audit / "terms.csv").write_text("Campaign ID,Ad group,Search term,Cost,Clicks,Conversions\n"
                                        "123,marble,أفضل تلميع,١٢٫٥,٢,١\n", encoding="utf-8")
        args = ["monitor", "demo", day, "--revision", "r001", "--lag", "1", "--budget", "300", "--campaign-id"]
        self.command(*args, "123")
        report = (audit / "report.html").read_text(encoding="utf-8")
        verify = ["monitor", "demo", day, "--verify", "--revision", "r001", "--campaign-id"]
        self.command(*verify, "123")
        shutil.copy(ROOT / "_templates/deployment.md", self.record)
        self.check_inputs(8, 9, day)
        self.assertIn("mismatched", self.command(*verify, "987", success=False))
        self.assertIn("-50.0%", report)
        self.assertIn("2024-10-14", report)
        (audit / "observation.md").write_text("updated review", encoding="utf-8")
        self.assertIn("stale", self.command(*verify, "123", success=False))
        for proposed in ['marble | "تلميع"', '* | "سعر جلي الرخام اليوم"', '* | [جلي رخام]']:
            (audit / "proposed.txt").write_text(proposed, encoding="utf-8")
            self.assertIn("conflict", self.command(*args, "123", success=False))
            self.assertTrue((audit / "check.md").read_text().startswith("fail:"))
            self.assertIn("failed", self.command(*verify, "123", success=False))
        self.command(*args, "456", success=False)
        self.assertFalse((audit / "report.html").exists())
        self.assertTrue(blocks('"جلي رخام"', "جَلي رخـام بالرياض"))
        self.assertFalse(blocks("[جلي رخام]", "جلي رخام بالرياض"))
        self.assertTrue(blocks('"جلي رخام"', "جلي رخام بالرياض"))


if __name__ == "__main__":
    unittest.main()
