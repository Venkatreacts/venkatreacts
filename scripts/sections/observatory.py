"""Research observatory: a sweeping radio dish feeding four telescope-style readout panels."""
from svgkit import MONO, SANS, THEMES, esc, frame, hud_corners, starfield

W, H = 1000, 400


def build(theme: str, data: dict) -> dict:
    c = THEMES[theme]
    accents = [c["violet"], c["saffron"], c["cyan"], c["cyan"]]
    panel = "#0B1020" if theme == "dark" else "#FFFFFF"
    body = [
        f'<rect width="{W}" height="{H}" rx="18" fill="{c["void"]}"/>',
        f'<g fill="{c["star"]}" opacity=".6">{starfield(260, 260, 40, 7)}</g>',
        # radio dish
        f'<g transform="translate(140 300)" fill="none" stroke="{c["text"]}" stroke-width="2" '
        f'stroke-linejoin="round"><path d="M-40 70L0 10L40 70M-24 70H24M0 10V-4"/>'
        f'<g class="dish"><path d="M-70 -40Q0 40 70 -40" stroke-width="3"/>'
        f'<path d="M-70 -40L0 -110L70 -40M0 -4L0 -110"/><circle cx="0" cy="-110" r="5" fill="{c["saffron"]}" '
        f'stroke="none"/>'
        + "".join(f'<circle class="wv w{i}" cx="0" cy="-110" r="14" stroke="{c["saffron"]}" stroke-width="1.5"/>'
                  for i in range(3))
        + "</g></g>",
        f'<text x="140" y="390" text-anchor="middle" font-family="{MONO}" font-size="14" fill="{c["dim"]}" '
        f'letter-spacing="2">DEEP-FIELD ARRAY</text>',
    ]
    for i, r in enumerate(data["research"]):
        x = 300 + (i % 2) * 340
        y = 24 + (i // 2) * 186
        a = accents[i]
        body.append(
            f'<rect x="{x}" y="{y}" width="320" height="166" rx="10" fill="{panel}" stroke="{c["hairline"]}"/>'
            + hud_corners(x + 6, y + 6, 308, 154, 12, "hc")
            + f'<text x="{x + 22}" y="{y + 36}" font-family="{MONO}" font-size="14" letter-spacing="1.5" '
            f'fill="{a}">{esc(r["tag"])}</text>'
            f'<text x="{x + 22}" y="{y + 68}" font-family="{SANS}" font-size="21" font-weight="700" '
            f'fill="{c["text"]}">{esc(r["title"])}</text>'
            + "".join(f'<text x="{x + 22}" y="{y + 100 + j * 24}" font-family="{MONO}" font-size="15" '
                      f'fill="{c["dim"]}">{esc(line)}</text>' for j, line in enumerate(r["lines"]))
            + "".join(f'<rect class="bar b{(i + k) % 5}" x="{x + 268 + k * 9}" y="{y + 22}" width="5" '
                      f'height="16" fill="{a}"/>' for k in range(4))
        )
    css = f".hc{{stroke:{c['dim']};stroke-width:1.5}}.wv{{opacity:0}}.bar{{transform-box:fill-box;transform-origin:50% 100%}}"
    motion = (".dish{animation:dish 9s ease-in-out infinite alternate;transform-origin:0 -20px}"
              "@keyframes dish{from{transform:rotate(-14deg)}to{transform:rotate(14deg)}}"
              ".wv{animation:wv 3s ease-out infinite;transform-box:fill-box;transform-origin:center}"
              ".w1{animation-delay:1s}.w2{animation-delay:2s}"
              "@keyframes wv{0%{opacity:.9;transform:scale(.4)}100%{opacity:0;transform:scale(4)}}"
              ".bar{animation:bar 1.6s ease-in-out infinite alternate}"
              + "".join(f".b{k}{{animation-delay:{k * 0.25:.2f}s}}" for k in range(5))
              + "@keyframes bar{from{transform:scaleY(.25)}to{transform:scaleY(1)}}")
    title = "Research observatory: " + "; ".join(f'{r["tag"]} {r["title"]}: {", ".join(r["lines"])}'
                                                 for r in data["research"])
    return {"observatory/observatory": frame(W, H, "".join(body), css, motion, title)}
