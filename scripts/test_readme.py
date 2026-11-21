import re
import unittest

import build
from test_build import ROOT

README = (ROOT / "README.md").read_text(encoding="utf-8")


def setUpModule():
    build.main()


class Readme(unittest.TestCase):
    def test_readme_links_resolve(self):
        refs = re.findall(r'(?:src|srcset|href)="([^"]+)"', README)
        local = [r for r in refs if not re.match(r"(https?:|mailto:|#)", r)]
        self.assertGreater(len(local), 20)
        for r in local:
            self.assertTrue((ROOT / r).exists(), r)

    def test_readme_pictures_have_light_fallback(self):
        pics = re.findall(r"<picture>(.*?)</picture>", README, re.S)
        self.assertGreater(len(pics), 8)
        for p in pics:
            self.assertIn("prefers-color-scheme: light", p)
            img = re.search(r'<img[^>]+src="([^"]+)"', p).group(1)
            self.assertNotIn("-dark", img)
            self.assertRegex(re.search(r"<img[^>]*>", p).group(0), r'alt="[^"]{8,}"')

    def test_readme_has_facts_text(self):
        text = re.sub(r"<[^>]+>", " ", README)
        for needle in ("SRMIST", "UROP", "IJIRT", "vo6649@srmist.edu.in", "NASA", "ISRO"):
            self.assertIn(needle, text)
        for p in build.load_data()["projects"]:
            self.assertIn(p["name"], text)

    def test_v2_sections_and_facts(self):
        data = build.load_data()
        text = re.sub(r"<[^>]+>", " ", README)
        self.assertIn(data["internship"], text)
        for p in data["papers"]:
            self.assertIn(p["pdf"], README)
            self.assertIn(f"assets/papers/ijirt-{p['id']}-light.svg", README)
        for p in data["projects"]:
            self.assertIn(f"assets/dossier/{p['id'].lower()}-light.svg", README)
        for a in ("assets/lab/lab-light.svg", "assets/neofetch/neofetch-light.svg", "assets/buttons/hire-light.svg",
                  "assets/dividers/03-light.svg"):
            self.assertIn(a, README)

    def test_no_vercel_widgets(self):
        self.assertNotIn("github-readme-stats", README)

    def test_old_assets_removed(self):
        for old in ("assets/identity", "assets/patches", "assets/pixel", "assets/hero/hero-static.svg", "assets/footer/orbital-footer.svg"):
            self.assertFalse((ROOT / old).exists(), old)


if __name__ == "__main__":
    unittest.main()
