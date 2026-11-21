"""Checks for the generated SVG assets. Run: python -m unittest discover -s scripts -v"""
import os
import re
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
MAX_SVG = 150_000
MAX_TOTAL = 1_500_000


def _strip_motion(css: str) -> str:
    """Remove the reduced-motion media block so we can inspect the static state."""
    i = css.find("@media (prefers-reduced-motion: no-preference)")
    if i < 0:
        return css
    depth, j = 0, css.index("{", i)
    for k in range(j, len(css)):
        depth += css[k] == "{"
        depth -= css[k] == "}"
        if depth == 0:
            return css[:i] + css[k + 1:]
    return css[:i]


def check_svg_text(text: str) -> list:
    problems = []
    if len(text.encode("utf-8")) > MAX_SVG:
        problems.append("too large")
    for bad, label in [(r"<script", "script"), (r"foreignObject", "foreignObject"),
                       (r"@font-face", "font-face"), (r"@import", "import"),
                       (r"(href|url\()\s*=?\s*[\"']?\s*https?:", "external ref")]:
        if re.search(bad, text, re.I):
            problems.append(label)
    try:
        root = ET.fromstring(text)
    except ET.ParseError as e:
        return problems + [f"xml: {e}"]
    vb = (root.get("viewBox") or "").split()
    if len(vb) == 4 and float(vb[2]) == 1000:
        for m in re.finditer(r"font-size[:=]\s*\"?([\d.]+)", text):
            if float(m.group(1)) < 14:
                problems.append(f"font-size {m.group(1)} < 14")
                break
    css = "".join(s.text or "" for s in root.iter("{http://www.w3.org/2000/svg}style"))
    static = _strip_motion(css)
    if re.search(r"\.t-[\w-]+[^{}]*\{[^}]*opacity\s*:\s*0(?![.\d])", static):
        problems.append("t-* hidden in static state")
    if "@keyframes" in css or "animate" in text:
        if "prefers-reduced-motion: no-preference" not in css and "<animate" not in text:
            problems.append("motion without reduced-motion guard")
    return problems


def check_svg(path) -> list:
    return check_svg_text(Path(path).read_text(encoding="utf-8"))


class CoreTests(unittest.TestCase):
    def test_dotfont_counts(self):
        import dotfont
        g, w = dotfont.render("I", 0, 0, 6, 2, "d")
        self.assertEqual(g.count("<circle"), sum(r.count("1") for r in dotfont.GLYPHS["I"]))
        self.assertEqual(w, 5 * 6)
        with self.assertRaises(KeyError):
            dotfont.render("~", 0, 0, 6, 2, "d")

    def test_escapes_and_unicode(self):
        import svgkit
        s = svgkit.frame(100, 50, f"<text>{svgkit.esc('R&D <AI> ¾ よろしく')}</text>", "", "", "t")
        root = ET.fromstring(s)
        self.assertIn("R&D <AI> ¾ よろしく", "".join(root.itertext()))

    def test_frame_has_reduced_motion(self):
        import svgkit
        s = svgkit.frame(10, 10, "", ".a{}", "@keyframes k{}", "t")
        self.assertIn("prefers-reduced-motion: no-preference", s)
        self.assertEqual(check_svg_text(s), [])

    def test_glow_only_dark(self):
        import svgkit
        self.assertIn("feGaussianBlur", svgkit.glow("dark", "g", "#fff"))
        self.assertEqual(svgkit.glow("light", "g", "#fff"), "")

    def test_check_svg_rules(self):
        ok = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 10"><text font-size="14">a</text></svg>'
        self.assertEqual(check_svg_text(ok), [])
        self.assertIn("script", check_svg_text(ok.replace("<text", "<script/><text")))
        self.assertIn("external ref", check_svg_text(ok.replace("<text", '<image href="https://x"/><text')))
        self.assertTrue(any("font-size" in p for p in check_svg_text(ok.replace('"14"', '"12"'))))
        hidden = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10"><style>.t-a{opacity:0}'
                  '</style></svg>')
        self.assertIn("t-* hidden in static state", check_svg_text(hidden))
        guarded = hidden.replace(".t-a{opacity:0}",
                                 "@media (prefers-reduced-motion: no-preference){.t-a{opacity:0}}")
        self.assertEqual(check_svg_text(guarded), [])
        self.assertIn("too large", check_svg_text(ok.replace("a</text>", "a" * 150_001 + "</text>")))


class AssetTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import build
        build.main()
        cls.svgs = sorted(ASSETS.rglob("*.svg"))

    def test_all_assets(self):
        bad = {str(p.relative_to(ROOT)): check_svg(p) for p in self.svgs}
        bad = {k: v for k, v in bad.items() if v}
        self.assertEqual(bad, {})
        total = sum(p.stat().st_size for p in ASSETS.rglob("*") if p.is_file() and p.suffix != ".pdf")
        self.assertLessEqual(total, MAX_TOTAL)

    def test_every_asset_has_both_themes(self):
        import build
        for name in build.generated_names():
            for theme in ("dark", "light"):
                self.assertTrue((ASSETS / f"{name}-{theme}.svg").exists(), f"{name}-{theme}")


def asset(name: str, theme: str = "dark") -> str:
    return (ASSETS / f"{name}-{theme}.svg").read_text(encoding="utf-8")


if __name__ == "__main__":
    unittest.main()
