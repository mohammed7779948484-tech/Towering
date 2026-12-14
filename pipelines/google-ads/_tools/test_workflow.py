"""Exercise the draft gates and private reporting in an isolated copy."""
from datetime import date, timedelta
from pathlib import Path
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
        self.record = self.root / "campaigns/demo"
        self.rev = self.record / "revisions/r001"
        self.command("ads", "new", "demo", "MNT-06")
        self.command("ads", "new", "demo", "MNT-06", success=False)
        path = self.rev / "04_build/campaign.yaml"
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

    def test_release_and_invalidation(self):
        self.command("ads", "check", "demo", "r001", "1", "--review", "test", success=False)
        for path in self.rev.glob("*/*.md"):
            content = path.read_text(encoding="utf-8").replace("TODO", "reviewed").replace("[ ]", "[x]")
            path.write_text(content, encoding="utf-8")
        with (self.rev / "02_research/keywords.csv").open("a", encoding="utf-8") as stream:
            stream.write("marble,جلي رخام,exact,buy,seed,2026-01-01,Riyadh,,,,keep,fit\n")
        for stage in range(1, 6):
            self.command("ads", "check", "demo", "r001", str(stage), "--review", "test")
        self.command("ads", "status", "demo", "r001")
        self.command("ads", "revise", "demo", "r001")
        self.assertFalse(list((self.record / "revisions/r002").glob("*/check.md")))
        build = self.rev / "04_build/campaign.yaml"
        build.write_text(build.read_text(encoding="utf-8").replace("max_cpc: 18", "max_cpc: 19"), encoding="utf-8")
        self.assertIn("stale 04", self.command("ads", "status", "demo", "r001", success=False))
        self.assertIn("CPC", self.command("ads", "check", "demo", "r001", "4", "--review", "test", success=False))

    def test_localized_audit(self):
        day = "2024-10-15"
        self.command("monitor", "demo", day, "--init")
        audit = self.record / "audits" / day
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
        self.assertIn("-50.0%", report)
        self.assertIn("2024-10-14", report)
        for proposed in ['marble | "تلميع"', '* | "سعر جلي الرخام اليوم"', '* | [جلي رخام]']:
            (audit / "proposed.txt").write_text(proposed, encoding="utf-8")
            self.assertIn("conflict", self.command(*args, "123", success=False))
            self.assertTrue((audit / "check.md").read_text().startswith("fail:"))
        self.command(*args, "456", success=False)
        self.assertFalse((audit / "report.html").exists())
        self.assertTrue(blocks('"جلي رخام"', "جَلي رخـام بالرياض"))
        self.assertFalse(blocks("[جلي رخام]", "جلي رخام بالرياض"))
        self.assertTrue(blocks('"جلي رخام"', "جلي رخام بالرياض"))


if __name__ == "__main__":
    unittest.main()
