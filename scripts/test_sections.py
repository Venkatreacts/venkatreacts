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


if __name__ == "__main__":
    unittest.main()
