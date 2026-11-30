"""ASCII renderers: a shaded, rotating ringed planet and a block-letter banner, emitted as SVG <text> rows.

Rotation is frame-based: F pre-rendered frames, CSS shows one at a time (steps), frame 0 is the static fallback.
"""
import math
import random

from svgkit import esc

RAMP = " .:-=+*#%@"
SHADOW_RAMP = " .:-="


def _rows(x, y, cw, rh, size, lines, cls="", fill=""):
    """Rows of ASCII art in one group translated to (x, y) and scaled so 14px glyphs render at `size` (art, not
    body text). Gradient fills resolve in this group's local space: local = (page - (x, y)) / (size / 14)."""
    k = size / 14
    attrs = f' class="{cls}"' if cls else ""
    attrs += f' fill="{fill}"' if fill else ""
    out = [f'<g transform="translate({x:.1f} {y:.1f}) scale({k:.4f})"{attrs}>']
    for i, ln in enumerate(lines):
        ln = ln.rstrip()
        if ln.strip():
            out.append(f'<text x="0" y="{i * rh / k:.1f}" xml:space="preserve" textLength="{len(ln) * cw / k:.1f}" '
                       f'lengthAdjust="spacing" font-size="14">{esc(ln)}</text>')
    out.append("</g>")
    return "".join(out)


def planet(cx, cy, radius, uid, frames=24, period=9.6, size=11, ring=True, seed=7):
    """Ringed gas giant centred at (cx, cy) px. Returns (svg, motion_css, static_css)."""
    cw, rh = size * 0.6, size * 1.0
    ra, rb, tilt = radius * 1.75, radius * 0.42, math.radians(-14)
    half_w = (ra if ring else radius) + cw * 2
    half_h = max(radius, rb * 1.2) + rh
    cols, nrows = int(2 * half_w / cw), int(2 * half_h / rh)
    x0, y0 = cx - cols * cw / 2, cy - nrows * rh / 2
    lx, ly, lz = -0.62, -0.48, 0.62
    n = math.sqrt(lx * lx + ly * ly + lz * lz)
    lx, ly, lz = lx / n, ly / n, lz / n
    rnd = random.Random(seed)
    storms = [(rnd.uniform(0, 2 * math.pi), rnd.uniform(-.5, .5), rnd.uniform(.18, .3)) for _ in range(3)]

    def cell(c, r):
        return x0 + (c + .5) * cw - cx, y0 + (r + .5) * rh - cy - rh * .3

    def ring_at(px, py):
        u = px * math.cos(tilt) - py * math.sin(tilt)
        v = px * math.sin(tilt) + py * math.cos(tilt)
        rr = math.sqrt((u / ra) ** 2 + (v / rb) ** 2)
        if not ring or not (.62 < rr < 1.0) or .80 < rr < .84:
            return None
        return rr, v > 0

    ring_front, ring_back = [], []
    for r in range(nrows):
        f, b = [], []
        for c in range(cols):
            px, py = cell(c, r)
            hit = ring_at(px, py)
            on_sphere = px * px + py * py <= radius * radius
            ch = " "
            if hit:
                rr, front = hit
                ch = "-=+*#%"[int((math.sin(rr * 55) * .5 + .5) * 5.99)]
            f.append(ch if hit and hit[1] else " ")
            b.append(ch if hit and not hit[1] and not on_sphere else " ")
        ring_front.append("".join(f))
        ring_back.append("".join(b))

    frame_svgs = []
    for k in range(frames):
        phase = 2 * math.pi * k / frames
        lines = []
        for r in range(nrows):
            row = []
            for c in range(cols):
                px, py = cell(c, r)
                d2 = px * px + py * py
                if d2 > radius * radius or ring_front[r][c] != " ":
                    row.append(" ")
                    continue
                nx, ny = px / radius, py / radius
                nz = math.sqrt(max(0.0, 1 - nx * nx - ny * ny))
                lam = max(0.0, nx * lx + ny * ly + nz * lz)
                lon, lat = math.atan2(nx, nz) + phase, math.asin(-ny)
                band = math.sin(lat * 9 + .7 * math.sin(lon * 2 + lat * 3)) * .5 + .5
                for slon, slat, sr in storms:
                    dl = (lon - slon + math.pi) % (2 * math.pi) - math.pi
                    if dl * dl + ((lat - slat) * 2.2) ** 2 < sr * sr:
                        band = 1.0
                v = lam * (.5 + .5 * band) + .1 * (.6 + .4 * band)
                row.append(RAMP[max(1, min(len(RAMP) - 1, int(v * (len(RAMP) - 1) + .5)))])
            lines.append("".join(row))
        frame_svgs.append(_rows(x0, y0 + rh, cw, rh, size, lines, f"fr{uid} f{uid}{k}", f"url(#pg{uid})"))

    k, ox, oy = size / 14, x0, y0 + rh
    L = lambda vx, vy: ((vx - ox) / k, (vy - oy) / k)
    (gx, gy), (rx1, _), (rx2, _) = L(cx - radius * .4, cy - radius * .4), L(cx - ra, 0), L(cx + ra, 0)
    defs = (f'<defs><radialGradient id="pg{uid}" cx="{gx:.1f}" cy="{gy:.1f}" r="{radius * 1.5 / k:.1f}" '
            f'gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#FFD9A0"/><stop offset=".45" '
            f'stop-color="#FF8A1F"/><stop offset="1" stop-color="#8B3A86"/></radialGradient>'
            f'<linearGradient id="rg{uid}" x1="{rx1:.1f}" x2="{rx2:.1f}" gradientUnits="userSpaceOnUse">'
            f'<stop offset="0" stop-color="#4FD1C5"/><stop offset=".5" stop-color="#C8D3F5"/>'
            f'<stop offset="1" stop-color="#8B7CF6"/></linearGradient></defs>')
    svg = (defs + _rows(x0, y0 + rh, cw, rh, size, ring_back, f"rb{uid}", f"url(#rg{uid})")
           + "".join(frame_svgs)
           + _rows(x0, y0 + rh, cw, rh, size, ring_front, f"rf{uid}", f"url(#rg{uid})"))
    step = 100 / frames
    static = f".fr{uid}{{opacity:0}}.f{uid}0{{opacity:1}}.rb{uid}{{opacity:.75}}"
    motion = (f".fr{uid}{{animation:p{uid} {period}s linear infinite}}"
              f"@keyframes p{uid}{{0%,{step:.3f}%{{opacity:1}}{step + .001:.3f}%,100%{{opacity:0}}}}"
              + "".join(f".f{uid}{k}{{animation-delay:{-period + k * period / frames:.3f}s}}" for k in range(frames)))
    return svg, motion, static


GLYPHS = {
    "V": ["#...#", "#...#", "#...#", ".#.#.", ".#.#.", "..#.."],
    "E": ["#####", "#....", "####.", "#....", "#....", "#####"],
    "N": ["#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#"],
    "K": ["#...#", "#..#.", "###..", "#..#.", "#...#", "#...#"],
    "Y": ["#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."],
}


def banner(word):
    """Block letters (each pixel = 2 chars) plus a 1-cell drop shadow. Returns (fg_lines, shadow_lines)."""
    rows = len(next(iter(GLYPHS.values())))
    bits = [[False] * (len(word) * 6) for _ in range(rows)]
    for i, ch in enumerate(word):
        for r, ln in enumerate(GLYPHS[ch]):
            for c, b in enumerate(ln):
                bits[r][i * 6 + c] = b == "#"
    w = len(bits[0]) + 1
    fg = ["".join("██" if c < w - 1 and bits[r][c] else "  " for c in range(w)) for r in range(rows + 1)
          if r < rows] + [" " * (2 * w)]
    sh = []
    for r in range(rows + 1):
        s = []
        for c in range(w):
            lit = r < rows and c < w - 1 and bits[r][c]
            src = r - 1 >= 0 and c - 1 >= 0 and c - 1 < w - 1 and bits[r - 1][c - 1]
            s.append("░░" if src and not lit else "  ")
        sh.append("".join(s))
    return fg, sh
