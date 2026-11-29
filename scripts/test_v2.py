"""v2 section tests. Run: python -m unittest discover -s scripts"""
import re
import unittest
import xml.etree.ElementTree as ET

import build
from test_build import check_svg_text

INTERN = "Open to internships: AI/ML research, computer vision, robotics & space tech, remote or on-site."
NS = "{http://www.w3.org/2000/svg}"


def _all(theme="dark"):
    data = build.load_data()
    out = {}
    for sec in __import__("sections").SECTIONS:
        out.update(sec(theme, data))
    return out


def ids(svg: str) -> set:
    return {e.get("id") for e in ET.fromstring(svg).iter() if e.get("id")}


def texts(svg: str) -> str:
    root = ET.fromstring(svg)
    return " ".join("".join(t.itertext()) for t in root.iter(NS + "text")) + " " + (root.get("aria-label") or "")


class V2(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = build.load_data()
        cls.dark, cls.light = _all("dark"), _all("light")

    def test_profile_v2_facts(self):
        self.assertEqual(self.data["internship"], INTERN)
        self.assertEqual([p["id"] for p in self.data["papers"]], ["205542", "205543", "205545"])
        for p in self.data["papers"]:
            self.assertTrue(p["pdf"].endswith(f"IJIRT{p['id']}_PAPER.pdf"))

    def test_icons(self):
        import icons
        self.assertIsNotNone(icons.path("python"))
        self.assertIsNone(icons.path("no-such-brand"))
        tile = icons.tile("Avionics", 0, 0, 40, "dark")
        self.assertIn(">AV<", tile.replace(" ", ""))
        self.assertIn("<path", icons.tile("Python", 0, 0, 40, "light"))

    def test_buttons_v2(self):
        for k in ("linkedin", "x", "mail", "resume", "hire"):
            s = self.dark[f"buttons/{k}"]
            self.assertIn("<path", s)
        self.assertIn("INTERNSHIP", texts(self.dark["buttons/hire"]))

    def test_dividers(self):
        divs = sorted(k for k in self.dark if k.startswith("dividers/"))
        self.assertGreaterEqual(len(divs), 8)
        for k in divs:
            self.assertRegex(texts(self.dark[k]), r"\d\d // [A-Z]")

    def test_hero_v2(self):
        s = self.dark["hero/hero"]
        self.assertGreaterEqual(s.count('class="frh f'), 24)  # rotating ASCII planet frames
        self.assertIn("█", s)  # block-letter name banner
        self.assertIn("open for internships", texts(s))
        self.assertIn("AI/ML · Research · Space Systems", texts(s))

    def test_lab(self):
        s = self.dark["lab/lab"]
        self.assertTrue({"telescope", "piano", "starchart", "easel", "desk", "window", "lights", "chess",
                         "notebook"} <= ids(s))

    def test_identity(self):
        s = self.dark["neofetch/neofetch"]
        t = texts(s)
        for needle in ("venky@srmist", "3 IJIRT", "open to internships"):
            self.assertIn(needle, t)
        self.assertIn("scope", ids(s))

    def test_dossiers(self):
        status = {"VNK-01": "LIVE", "VNK-02": "LIVE", "VNK-03": "LIVE", "VNK-04": "OPEN SOURCE",
                  "VNK-05": "CLASSIFIED", "VNK-06": "CLASSIFIED"}
        for p in self.data["projects"]:
            s = self.dark[f"dossier/{p['id'].lower()}"]
            t = texts(s)
            self.assertIn(status[p["id"]], t)
            self.assertIn(p["name"].upper(), t)
            self.assertIn(f"viz-{p['glyph']}", ids(s))

    def test_papers(self):
        for p in self.data["papers"]:
            t = texts(self.dark[f"papers/ijirt-{p['id']}"])
            self.assertIn("IJIRT", t)
            self.assertIn(p["metric"], t)

    def test_stack_tiles(self):
        t = texts(self.dark["stack/stack"])
        for items in self.data["stack"].values():
            for it in items:
                self.assertIn(it, t)

    def test_no_cars_anywhere(self):
        import re
        from test_build import ROOT
        bad = re.compile(r"Jesko|Koenigsegg|hypercar|cars", re.I)
        for th in (self.dark, self.light):
            for k, s in th.items():
                self.assertIsNone(bad.search(s), k)
        self.assertIsNone(bad.search((ROOT / "README.md").read_text(encoding="utf-8")))

    def test_notebook_and_sidequests(self):
        self.assertIn("gothic", ids(self.dark["eggs/notebook"]))
        self.assertTrue({"chess", "piano", "craft", "stargaze"} <= ids(self.dark["eggs/sidequests"]))

    def test_v2_svgs_valid_both_themes(self):
        big = ("hero/", "lab/")
        for th in (self.dark, self.light):
            for k, s in th.items():
                probs = [p for p in check_svg_text(s) if not (p == "too large" and k.startswith(big))]
                self.assertEqual(probs, [], k)
                if k.startswith(big):
                    self.assertLessEqual(len(s.encode()), 220_000, k)

    def test_text_fits(self):
        """Rough width check: mono glyph ~0.6em; nothing may start or run past the viewBox."""
        for k, s in self.dark.items():
            root = ET.fromstring(s)
            w = float(root.get("viewBox").split()[2])
            for t in root.iter(NS + "text"):
                if t.get("x") is None or t.get("transform"):
                    continue
                x, fs = float(t.get("x")), float(t.get("font-size") or 14)
                n = len("".join(t.itertext()))
                est = n * fs * 0.6
                a = t.get("text-anchor")
                lo, hi = (x - est, x) if a == "end" else (x - est / 2, x + est / 2) if a == "middle" else (x, x + est)
                self.assertGreaterEqual(lo, -2, f"{k}: {''.join(t.itertext())!r}")
                self.assertLessEqual(hi, w + 2, f"{k}: {''.join(t.itertext())!r}")


if __name__ == "__main__":
    unittest.main()
