"""Brand glyphs from vendored Simple Icons (CC0, data/icons/index.json), with monogram fallback."""
import json
from functools import lru_cache
from pathlib import Path

from svgkit import MONO, THEMES, esc

INDEX = Path(__file__).resolve().parent.parent / "data" / "icons" / "index.json"
SLUG = {"Python": "python", "C": "c", "C++": "cplusplus", "Java": "openjdk", "Swift": "swift", "SQL": "mysql",
        "PyTorch": "pytorch", "TensorFlow": "tensorflow", "OpenCV": "opencv", "LangChain": "langchain",
        "NLP": "huggingface", "MERN": "mongodb", "REST APIs": "fastapi", "Streamlit": "streamlit", "React": "react",
        "ROS": "ros", "Arduino": "arduino", "Git": "git", "Linux": "linux", "CUDA": "nvidia", "AutoCAD": "autodesk",
        "UI/UX": "figma", "Qiskit": "qiskit", "Agentic AI": "anthropic"}


@lru_cache(maxsize=None)
def _index() -> dict:
    return json.loads(INDEX.read_text(encoding="utf-8"))["icons"]


def path(slug: str):
    """(d, hex) for a vendored slug, or None."""
    i = _index().get(slug)
    return (i["d"], i["hex"]) if i else None


def _lum(hexs: str) -> float:
    r, g, b = (int(hexs[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def color(hexs: str, theme: str) -> str:
    """Brand colour when it reads on the theme background, otherwise the theme ink."""
    ok = _lum(hexs) > 0.22 if theme == "dark" else _lum(hexs) < 0.62
    return f"#{hexs}" if ok else THEMES[theme]["text"]


def glyph(slug: str, x: float, y: float, size: float, theme: str, fill: str = "") -> str:
    p = path(slug)
    if not p:
        return ""
    return (f'<path transform="translate({x} {y}) scale({size / 24:.4f})" fill="{fill or color(p[1], theme)}" '
            f'd="{p[0]}"/>')


def monogram(name: str) -> str:
    letters = [w[0] for w in name.replace("/", " ").split() if w[0].isalnum()]
    return ("".join(letters[:2]) if len(letters) > 1 else name[:2]).upper()


def tile(name: str, x: float, y: float, size: float, theme: str) -> str:
    """Square icon tile: brand glyph if known, else a monogram."""
    c = THEMES[theme]
    bg = "#0E1428" if theme == "dark" else "#FFFFFF"
    box = (f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="{size * .24:.1f}" fill="{bg}" '
           f'stroke="{c["hairline"]}"/>')
    slug = SLUG.get(name)
    if slug and path(slug):
        pad = size * .22
        return box + glyph(slug, x + pad, y + pad, size - 2 * pad, theme)
    return box + (f'<text x="{x + size / 2}" y="{y + size * .64:.1f}" text-anchor="middle" font-family="{MONO}" '
                  f'font-size="{max(14, size * .36):.0f}" font-weight="700" fill="{c["saffron"]}">'
                  f'{esc(monogram(name))}</text>')
