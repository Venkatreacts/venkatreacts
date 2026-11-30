import os
import shutil
import tempfile
import unittest
from datetime import date, datetime, timezone
from pathlib import Path
from unittest import mock

import telemetry
from test_build import ROOT, check_svg_text

STATS = dict(commits_year=321, prs=12, stars=45, repos=24, streak=7,
             langs=[("Python", 0.6), ("TypeScript", 0.25), ("C++", 0.15)])
NOW = datetime(2026, 11, 21, 6, 0, tzinfo=timezone.utc)


class Telemetry(unittest.TestCase):
    def setUp(self):
        base = ROOT / ".superpowers"
        base.mkdir(exist_ok=True)
        self.tmp = Path(tempfile.mkdtemp(dir=base))

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_render_fields(self):
        for theme in ("dark", "light"):
            s = telemetry.render(STATS, theme, NOW)
            for needle in ("321", "12", "45", "24", "MISSION ELAPSED", "2026-11-21", "Python", "C++"):
                self.assertIn(needle, s)
            self.assertIn(str((date(2026, 11, 21) - date(2024, 8, 1)).days), s)
            self.assertEqual(check_svg_text(s), [])

    def test_query_public_only(self):
        self.assertIn("privacy:PUBLIC", telemetry.QUERY)

    def test_streak(self):
        today = date(2026, 11, 21)
        days = [(date(2026, 11, d), c) for d, c in [(16, 1), (17, 0), (18, 3), (19, 2), (20, 5), (21, 4)]]
        self.assertEqual(telemetry.streak(days, today), 4)
        days[-1] = (today, 0)  # nothing yet today: count back from yesterday
        self.assertEqual(telemetry.streak(days, today), 3)
        self.assertEqual(telemetry.streak([], today), 0)

    def test_telemetry_failure_keeps_file(self):
        f = self.tmp / "telemetry-dark.svg"
        f.write_text("OLD", encoding="utf-8")
        with mock.patch.dict(os.environ, {"GITHUB_TOKEN": "x"}), \
                mock.patch.object(telemetry, "fetch", side_effect=RuntimeError("api down")):
            self.assertEqual(telemetry.main(["--out", str(self.tmp)]), 1)
        self.assertEqual(f.read_text(encoding="utf-8"), "OLD")
        self.assertFalse((self.tmp / "telemetry-light.svg").exists())

    def test_no_token(self):
        with mock.patch.dict(os.environ, {"GITHUB_TOKEN": ""}):
            self.assertEqual(telemetry.main(["--out", str(self.tmp)]), 1)
        self.assertEqual(list(self.tmp.iterdir()), [])

    def test_success_writes_both(self):
        with mock.patch.dict(os.environ, {"GITHUB_TOKEN": "x"}), \
                mock.patch.object(telemetry, "fetch", return_value=STATS):
            self.assertEqual(telemetry.main(["--out", str(self.tmp)]), 0)
        self.assertEqual(sorted(p.name for p in self.tmp.iterdir()), ["telemetry-dark.svg", "telemetry-light.svg"])


if __name__ == "__main__":
    unittest.main()
