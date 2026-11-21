"""Content tests for each generated section. Assets are built once by test_build.AssetTests or here."""
import re
import unittest

import build
from test_build import asset


def setUpModule():
    build.main()


class HeroButtons(unittest.TestCase):
    def test_hero_contains_name_and_pad(self):
        for t in ("dark", "light"):
            s = asset("hero/hero", t)
            self.assertIn('class="t-name', s)
            self.assertIn("PAD 9¾", s)
            self.assertIn("T-3", s)
            self.assertIn("AI/ML · Research · Space Systems", s)

    def test_buttons_size(self):
        for b in ("linkedin", "x", "mail", "resume"):
            for t in ("dark", "light"):
                s = asset(f"buttons/{b}", t)
                w, h = map(float, re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', s).groups())
                self.assertEqual(h, 40)
                self.assertTrue(150 <= w <= 190, (b, w))
                label = re.search(r'class="lbl"[^>]*>([^<]+)<', s).group(1)
                self.assertEqual(label, label.upper())


class TerminalPatches(unittest.TestCase):
    def test_terminal_lines(self):
        for t in ("dark", "light"):
            s = asset("terminal/terminal", t)
            for needle in ("$ whoami", "$ cat status.txt", "$ ./now --researching", "$ ls awards/",
                           "$ lumos", "SRMIST &#x27;28" if "&#x27;" in s else "SRMIST '28"):
                self.assertIn(needle, s)

    def test_patches_unique(self):
        bodies = [asset(f"patches/patch-0{i}") for i in range(1, 7)]
        self.assertEqual(len(set(bodies)), 6)
        for b in bodies:
            self.assertIn('class="orbit"', b)


class ObservatoryWinsStack(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = build.load_data()

    def test_observatory_readouts(self):
        s = asset("observatory/observatory")
        for needle in ("0.930", "90.9%", "NASA", "ISRO IRSS", "depth", "Depth completion"):
            self.assertIn(needle, s)

    def test_constellation_stars(self):
        s = asset("constellation/constellation")
        self.assertEqual(len(re.findall(r'class="star( win)?"', s)), len(self.data["awards"]))
        wins = sum(a["tier"] == "winner" for a in self.data["awards"])
        self.assertEqual(s.count('class="star win"'), wins)

    def test_constellation_labels_inside(self):
        s = asset("constellation/constellation") + asset("eggs/map")
        for x, size, txt in re.findall(r'<text x="([\d.]+)" y="[\d.]+" text-anchor="middle"[^>]*font-size="(\d+)"'
                                       r'[^>]*>([^<]+)<', s):
            half = len(txt) * int(size) * 0.56 / 2
            self.assertGreaterEqual(float(x) - half, 10, txt)
            self.assertLessEqual(float(x) + half, 990, txt)

    def test_observatory_titles_fit(self):
        for r in self.data["research"]:
            self.assertLessEqual(len(r["title"]) * 21 * 0.56, 240, r["title"])  # panel text room left of bars

    def test_stack_rows(self):
        s = asset("stack/stack")
        self.assertEqual(s.count('class="row"'), len(self.data["stack"]))
        for techs in self.data["stack"].values():
            for t in techs:
                self.assertIn(f">{t}<", s)


class FandomFooter(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = build.load_data()

    def test_lights_spell(self):
        s = asset("eggs/lights")
        for ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
            self.assertEqual(s.count(f'class="bulb b-{ch}"'), 1, ch)
        seq = re.search(r'data-seq="([A-Z ]+)"', s).group(1)
        self.assertIn("HIRE ME", seq)
        self.assertIn("RUN CODE", seq)
        for ch in set("HIREMERUNCODE"):
            self.assertIn(f"@keyframes k{ch}", s)

    def test_notebook(self):
        for t in ("dark", "light"):
            s = asset("eggs/notebook", t)
            self.assertIn("cardio_risk_model.fit()", s)
            self.assertGreaterEqual(s.count('class="rule"'), 4)
            self.assertIn('class="apple', s)

    def test_map_stops_in_order(self):
        s = asset("eggs/map")
        stops = re.findall(r'class="stop"[^>]*data-label="([^"]+)"', s)
        self.assertEqual(stops, [j["label"].replace("&", "&amp;") for j in self.data["journey"]])
        self.assertIn('class="steps"', s)

    def test_footer(self):
        s = asset("footer/footer")
        self.assertIn("mischief managed · signal acquired", s)
        self.assertIn("KEEP LOOKING UP", s)

    def test_upside_down_and_sidequests(self):
        self.assertIn("THE UPSIDE DOWN", asset("eggs/upside-down"))
        sq = asset("eggs/sidequests")
        self.assertIn("1900", sq)
        self.assertIn("日本語", sq)
        self.assertIn("<svg", asset("eggs/apple"))

    def test_wide_panels_fit(self):
        for name in ("eggs/sidequests", "stack/stack"):
            s = asset(name)
            for x, w in re.findall(r'<rect x="([\d.]+)" y="[\d.]+" width="([\d.]+)"', s):
                self.assertLessEqual(float(x) + float(w), 990, (name, x, w))

    def test_no_franchise_names(self):
        bad = re.compile(r"Stranger Things|Death Note|Harry Potter|Hogwarts|Netflix|Ryuk|Kira\b|Marauder", re.I)
        for p in build.ASSETS.rglob("*.svg"):
            self.assertIsNone(bad.search(p.read_text(encoding="utf-8")), p.name)


if __name__ == "__main__":
    unittest.main()
