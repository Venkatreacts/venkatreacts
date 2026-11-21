"""Mission patches: one original satellite-style badge per project, with a rotating orbit ring."""
from svgkit import MONO, THEMES, esc, frame

S = 140
ACCENTS = ["saffron", "violet", "cyan", "cyan", "saffron", "violet"]

GLYPHS = {  # drawn around (0,0), roughly within r=26
    "wave": '<circle r="22"/><ellipse rx="9" ry="22"/><path d="M-22 0H22"/>'
            '<path class="pulse" stroke-width="2.4" d="M-30 4l8 0 4-12 6 20 6-16 5 8h11"/>',
    "qubit": '<circle r="23"/><ellipse rx="23" ry="7" stroke-dasharray="3 3"/>'
             '<path stroke-width="2.4" d="M0 0L12 -17"/><circle cx="12" cy="-17" r="3" class="fillA"/>'
             '<circle r="2" class="fillA"/>',
    "wheel": '<circle r="20"/><circle r="3"/>'
             + "".join(f'<path d="M0 0L{x} {y}"/>' for x, y in ((20, 0), (-20, 0), (0, 20), (0, -20),
                                                                (14, 14), (-14, -14), (14, -14), (-14, 14)))
             + '<path stroke-width="2.4" d="M-28 18l12-8 9 5 21-21"/><path d="M9 -8h5v5"/>',
    "shield": '<path d="M0 -25L20 -17V0C20 13 10 21 0 26C-10 21 -20 13 -20 0V-17Z"/>'
              '<circle cx="-7" cy="-4" r="3" class="fillA"/><circle cx="8" cy="-6" r="3" class="fillA"/>'
              '<circle cx="0" cy="10" r="3" class="fillA"/><path d="M-7 -4L8 -6L0 10Z"/>',
    "leaf": '<path d="M-20 20C-22 -6 -4 -22 22 -22C22 4 6 22 -20 20Z"/><path d="M-20 20L12 -12"/>'
            '<path d="M-8 8l-6-8M2 -2l-4-10M2 -2l10 4"/>'
            '<path class="scan" stroke-width="2" d="M-26 -6H26"/>',
    "gauge": '<path d="M-24 8A24 24 0 0 1 24 8"/><path d="M-18 8A18 18 0 0 1 -10 -7" stroke-width="4" class="ok"/>'
             '<path d="M14 -4A18 18 0 0 1 18 8" stroke-width="4" class="risk"/>'
             '<path class="needle" stroke-width="2.4" d="M0 8L12 -10"/><circle cy="8" r="3" class="fillA"/>'
             '<path d="M-14 18H14"/>',
}


def _patch(p: dict, i: int, theme: str) -> str:
    c = THEMES[theme]
    a = c[ACCENTS[i]]
    bg = "#0B1020" if theme == "dark" else "#FFFFFF"
    body = (
        f'<circle cx="70" cy="70" r="66" fill="{bg}" stroke="{c["hairline"]}"/>'
        f'<circle cx="70" cy="70" r="58" fill="none" stroke="{a}" stroke-opacity=".35" stroke-dasharray="1 5"/>'
        f'<g transform="translate(70 70) rotate(-18) scale(1 .42)"><g class="orbit">'
        f'<circle r="60" fill="none" stroke="{a}" stroke-opacity=".55"/>'
        f'<circle cx="60" r="4" fill="{a}"/></g></g>'
        f'<g transform="translate(70 66)" fill="none" stroke="{c["text"]}" stroke-width="1.6" '
        f'stroke-linecap="round" stroke-linejoin="round">{GLYPHS[p["glyph"]]}</g>'
        f'<text x="70" y="118" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="700" '
        f'letter-spacing="2" fill="{a}">{esc(p["id"])}</text>'
    )
    css = (f".fillA{{fill:{a};stroke:none}}.ok{{stroke:{c['cyan']}}}.risk{{stroke:{c['red']}}}"
           f".pulse,.scan,.needle{{stroke:{a}}}")
    motion = (".orbit{animation:o 20s linear infinite}@keyframes o{to{transform:rotate(360deg)}}"
              ".scan{animation:sc 3s ease-in-out infinite alternate}@keyframes sc{from{transform:translateY(-14px)}"
              "to{transform:translateY(16px)}}"
              ".needle{animation:nd 4s ease-in-out infinite alternate;transform-origin:0 8px}"
              "@keyframes nd{from{transform:rotate(-70deg)}to{transform:rotate(0)}}"
              ".pulse{stroke-dasharray:80;animation:pu 3s linear infinite}@keyframes pu{from{stroke-dashoffset:160}"
              "to{stroke-dashoffset:0}}")
    return frame(S, S, body, css, motion, f'{p["id"]} {p["name"]} mission patch')


def build(theme: str, data: dict) -> dict:
    return {f"patches/patch-0{i + 1}": _patch(p, i, theme) for i, p in enumerate(data["projects"])}
