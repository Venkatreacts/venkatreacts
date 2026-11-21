"""Generate every static SVG in assets/ from data/profile.json.  Run: python scripts/build.py"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
ROOT = HERE.parent
ASSETS = ROOT / "assets"

from sections import SECTIONS  # noqa: E402


def load_data() -> dict:
    return json.loads((ROOT / "data" / "profile.json").read_text(encoding="utf-8"))


def generated_names() -> list:
    data = load_data()
    return sorted({name for sec in SECTIONS for name in sec("dark", data)})


def main() -> None:
    data = load_data()
    for theme in ("dark", "light"):
        for sec in SECTIONS:
            for name, svg in sec(theme, data).items():
                out = ASSETS / f"{name}-{theme}.svg"
                out.parent.mkdir(parents=True, exist_ok=True)
                out.write_text(svg, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
