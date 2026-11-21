"""Constellation VNK-A: each achievement is a star; winners burn saffron."""
from svgkit import MONO, SANS, THEMES, esc, frame, glow, fx, starfield

W, H = 1000, 360
POS = [(110, 90), (260, 210), (410, 100), (555, 230), (700, 110), (840, 225), (925, 90)]


def build(theme: str, data: dict) -> dict:
    c = THEMES[theme]
    awards = data["awards"]
    pts = POS[:len(awards)]
    tier_col = {"winner": c["saffron"], "medal": c["cyan"], "top": c["violet"], "participant": c["dim"]}
    tier_r = {"winner": 7, "medal": 6, "top": 5, "participant": 4}
    body = [
        f'<defs>{glow(theme, "sg", c["saffron"], 4)}</defs>',
        f'<rect width="{W}" height="{H}" rx="18" fill="{c["void"]}"/>',
        f'<g fill="{c["star"]}" opacity=".55">{starfield(W, H, 110, 99, "bg")}</g>',
        f'<polyline class="line" fill="none" stroke="{c["hairline"]}" stroke-width="1.5" '
        f'points="{" ".join(f"{x},{y}" for x, y in pts)}"/>',
        f'<text x="28" y="{H - 22}" font-family="{MONO}" font-size="14" letter-spacing="2" fill="{c["dim"]}">'
        f'CONSTELLATION VNK-A · {len(awards)} OBSERVED · MAG = RESULT</text>',
    ]
    for i, (a, (x, y)) in enumerate(zip(awards, pts)):
        cls = "star win" if a["tier"] == "winner" else "star"
        col = tier_col[a["tier"]]
        r = tier_r[a["tier"]]
        filt = fx(theme, "sg") if a["tier"] == "winner" else ""
        body.append(
            f'<g class="tw t{i % 4}"><circle class="{cls}" cx="{x}" cy="{y}" r="{r}" fill="{col}"{filt}/>'
            f'<path d="M{x - r * 2.4} {y}H{x + r * 2.4}M{x} {y - r * 2.4}V{y + r * 2.4}" stroke="{col}" '
            f'stroke-width="1" opacity=".6"/></g>'
            f'<text x="{x}" y="{y + 34}" text-anchor="middle" font-family="{SANS}" font-size="15" '
            f'font-weight="600" fill="{c["text"]}">{esc(a["label"])}</text>'
            f'<text x="{x}" y="{y + 54}" text-anchor="middle" font-family="{MONO}" font-size="14" '
            f'letter-spacing="1.5" fill="{col}">{esc(a["result"])}</text>'
        )
    motion = (".line{stroke-dasharray:1400;animation:ln 10s ease-in-out infinite}"
              "@keyframes ln{0%{stroke-dashoffset:1400}40%,100%{stroke-dashoffset:0}}"
              ".tw{animation:tw 3.2s ease-in-out infinite}"
              + "".join(f".t{k}{{animation-delay:{k * 0.8:.1f}s}}" for k in range(4))
              + "@keyframes tw{50%{opacity:.45}}")
    title = "Achievements: " + "; ".join(f'{a["label"]} {a["result"]}' for a in awards)
    return {"constellation/constellation": frame(W, H, "".join(body), "", motion, title)}
