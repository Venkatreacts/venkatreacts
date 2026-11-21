"""The Upside Down divider: the starfield mirrors into a red world with drifting spores."""
import random

from svgkit import SERIF, MONO, THEMES, frame, glow, fx, starfield

W, H = 1000, 200
MID = 92


def build(theme: str, data: dict) -> dict:
    c = THEMES[theme]
    under = "#14050A" if theme == "dark" else "#F3DEDC"
    red = c["red"]
    rnd = random.Random(11)
    spores = "".join(
        f'<circle class="sp s{i % 5}" cx="{rnd.uniform(20, W - 20):.0f}" cy="{rnd.uniform(MID + 20, H - 10):.0f}" '
        f'r="{rnd.choice((1.2, 1.6, 2.2))}"/>' for i in range(46))
    stars = starfield(W, MID, 70, 3)
    body = [
        f'<defs>{glow(theme, "rg", red, 3)}<clipPath id="top"><rect width="{W}" height="{MID}"/></clipPath>'
        f'<clipPath id="bot"><rect y="{MID}" width="{W}" height="{H - MID}"/></clipPath></defs>',
        f'<rect width="{W}" height="{H}" rx="16" fill="{under}"/>',
        f'<rect width="{W}" height="{MID}" rx="16" fill="{c["void"]}"/>',
        f'<rect y="{MID - 16}" width="{W}" height="16" fill="{c["void"]}"/>',
        f'<g clip-path="url(#top)" fill="{c["star"]}">{stars}</g>',
        f'<g clip-path="url(#bot)" fill="{red}" opacity=".7" transform="translate(0 {2 * MID}) scale(1 -1)">'
        f'{stars}</g>',
        f'<path class="rift" d="M0 {MID}H{W}" stroke="{red}" stroke-width="2"{fx(theme, "rg")}/>',
        f'<g fill="{red}" opacity=".8">{spores}</g>',
        f'<text class="flick" x="{W / 2}" y="{MID - 30}" text-anchor="middle" font-family="{SERIF}" font-size="38" '
        f'font-weight="700" letter-spacing="10" fill="none" stroke="{red}" stroke-width="1.6" '
        f'transform="rotate(180 {W / 2} {MID + 6})"{fx(theme, "rg")}>THE UPSIDE DOWN</text>',
        f'<text x="24" y="{MID - 14}" font-family="{MONO}" font-size="14" fill="{c["dim"]}" letter-spacing="2">'
        f'SIGNAL INVERTED ↓</text>',
    ]
    motion = (".sp{animation:sp 7s linear infinite}"
              + "".join(f".s{k}{{animation-delay:-{k * 1.3:.1f}s}}" for k in range(5))
              + "@keyframes sp{0%{transform:translate(0,30px);opacity:0}20%{opacity:.9}"
              "100%{transform:translate(14px,-70px);opacity:0}}"
              ".flick{animation:fl 5s steps(1) infinite}@keyframes fl{0%,100%{opacity:1}8%{opacity:.3}"
              "10%{opacity:1}12%{opacity:.4}14%{opacity:1}63%{opacity:.6}65%{opacity:1}}"
              ".rift{animation:rf 4s ease-in-out infinite alternate}@keyframes rf{to{opacity:.4}}")
    return {"eggs/upside-down": frame(W, H, "".join(body), "", motion,
                                      "THE UPSIDE DOWN: the starfield mirrors into a red world with drifting spores")}
