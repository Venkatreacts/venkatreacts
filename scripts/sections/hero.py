"""Hero v3: an animated ASCII deep-space scene. Twinkling ASCII starfield, a shaded ringed gas giant that rotates
frame by frame, a comet, and the name in block letters with a typed status line. Same dark panel in both themes."""
import random

import asciiart
from svgkit import MONO, esc, frame

W, H = 1000, 420
BG = "#04060D"


def _stars(seed=11):
    rnd = random.Random(seed)
    out = []
    for i in range(170):
        x, y = rnd.uniform(8, W - 8), rnd.uniform(14, H - 8)
        ch = rnd.choice("..........'`*+·")
        size = 14
        out.append(f'<text class="s s{i % 5}" x="{x:.0f}" y="{y:.0f}" font-size="{size}" '
                   f'fill="{rnd.choice(("#C8D3F5", "#8A94AD", "#FFFFFF", "#4FD1C5"))}">{esc(ch)}</text>')
    return "".join(out)


def build(theme: str, data: dict) -> dict:
    p_svg, p_motion, p_static = asciiart.planet(765, 200, 132, "h", frames=24, period=12, size=11)
    fg, sh = asciiart.banner("VENKY")
    bx, by, cw, rh, fs = 46, 70, 8.4, 15, 14
    rows = lambda lines, fill, cls: asciiart._rows(bx, by, cw, rh, fs, lines, cls, fill)
    status = "> status: open for internships · remote or on-site"
    body = (
        f'<defs><linearGradient id="ng" x1="0" x2="420" gradientUnits="userSpaceOnUse">'
        f'<stop offset="0" stop-color="#4FD1C5"/><stop offset=".55" stop-color="#8B7CF6"/>'
        f'<stop offset="1" stop-color="#FF8A1F"/></linearGradient></defs>'
        f'<rect width="{W}" height="{H}" rx="16" fill="{BG}"/>'
        f'<g font-family="{MONO}">{_stars()}'
        f'<g class="comet"><text x="0" y="0" font-size="14" fill="#C8D3F5" xml:space="preserve">'
        f'{esc("· . -- == ≡≡>")}</text></g>'
        + p_svg
        + rows(sh, "#34406A", "sh") + rows(fg, "url(#ng)", "name")
        + f'<text x="{bx}" y="{by + 7 * rh + 20}" font-size="20" font-weight="700" fill="#E6EAF2">'
          f'Venkatanathan O R V</text>'
        f'<text x="{bx}" y="{by + 7 * rh + 46}" font-size="14" fill="#8A94AD">'
        f'AI/ML · Research · Space Systems  ·  B.Tech CSE (AI &amp; ML) · SRMIST \'28</text>'
        f'<g class="typ"><text x="{bx}" y="{by + 7 * rh + 84}" font-size="14" fill="#FF8A1F" textLength="{len(status) * 8.4:.0f}">{esc(status)}</text></g>'
        f'<rect class="cur" x="{bx + len(status) * 8.4 + 4}" y="{by + 7 * rh + 72}" width="8" height="15" fill="#FF8A1F"/>'
        "</g>"
    )
    css = p_static + ".s{opacity:.8}"
    motion = (p_motion
              + ".s{animation:tw 4s ease-in-out infinite}@keyframes tw{50%{opacity:.15}}"
              + "".join(f".s{i}{{animation-delay:-{i * .8:.1f}s;animation-duration:{3 + i * .7:.1f}s}}" for i in range(5))
              + ".comet{animation:cm 9s linear infinite}@keyframes cm{0%{transform:translate(-140px,40px);opacity:0}"
                "5%{opacity:1}35%{transform:translate(520px,150px);opacity:0}100%{transform:translate(520px,150px);"
                "opacity:0}}"
              + ".typ{animation:ty 6s steps(44) infinite}@keyframes ty{0%{clip-path:inset(0 100% 0 0)}"
                "60%,100%{clip-path:inset(0 0 0 0)}}"
              + ".cur{animation:bl 1s steps(1) infinite}@keyframes bl{50%{opacity:0}}")
    title = ("Venkatanathan O R V (VENKY) in block letters, AI/ML · Research · Space Systems, status: open for "
             "internships. An animated ASCII deep-space scene: a shaded ringed gas giant rotating in 24 frames, "
             "a twinkling starfield and a passing comet.")
    return {"hero/hero": frame(W, H, body, css, motion, title)}
