"""Systems matrix: each technology is a dotted pill with its brand glyph (or monogram), powering on in a scan wave."""
import icons
from svgkit import MONO, THEMES, esc, frame

W, ROW, TOP = 1000, 54, 58


def build(theme: str, data: dict) -> dict:
    c = THEMES[theme]
    rows = list(data["stack"].items())
    H = TOP + ROW * len(rows) + 18
    accents = [c["saffron"], c["cyan"], c["violet"], c["saffron"], c["cyan"], c["violet"]]
    dot_bg = "#1A2340" if theme == "dark" else "#E4E0D6"
    body = [
        f'<defs><pattern id="dots" width="6" height="6" patternUnits="userSpaceOnUse">'
        f'<circle cx="3" cy="3" r="1.1" fill="{dot_bg}"/></pattern></defs>',
        f'<rect width="{W}" height="{H}" rx="18" fill="{c["void"]}"/>',
        f'<text x="28" y="36" font-family="{MONO}" font-size="14" letter-spacing="2" fill="{c["dim"]}">'
        f'SYSTEMS MATRIX · POWER-ON SELF TEST</text>',
        f'<text x="{W - 28}" y="36" text-anchor="end" font-family="{MONO}" font-size="14" fill="{c["cyan"]}">'
        f'ALL SYSTEMS NOMINAL</text>',
    ]
    for r, (label, techs) in enumerate(rows):
        y = TOP + r * ROW
        a = accents[r % len(accents)]
        g = [f'<text x="28" y="{y + 27}" font-family="{MONO}" font-size="14" letter-spacing="1.5" '
             f'fill="{c["dim"]}">{esc(label.upper())}</text>']
        x = 200
        for k, t in enumerate(techs):
            w = len(t) * 9.6 + 52
            g.append(f'<g class="pl d{k}"><rect x="{x}" y="{y + 4}" width="{w:.0f}" height="34" rx="17" '
                     f'fill="url(#dots)" stroke="{a}" stroke-opacity=".7"/>'
                     + icons.tile(t, x + 6, y + 10, 22, theme) +
                     f'<text x="{x + 36}" y="{y + 26}" font-family="{MONO}" font-size="15" '
                     f'fill="{c["text"]}">{esc(t)}</text></g>')
            x += w + 10
        body.append(f'<g class="row">{"".join(g)}</g>')
    motion = (".pl{animation:pw 5s ease-in-out infinite}"
              + "".join(f".d{k}{{animation-delay:{k * 0.18:.2f}s}}" for k in range(8))
              + "@keyframes pw{0%,100%{opacity:1}12%{opacity:.35}24%{opacity:1}}")
    title = "Tech stack: " + "; ".join(f"{k}: {', '.join(v)}" for k, v in rows)
    return {"stack/stack": frame(W, H, "".join(body), "", motion, title)}
