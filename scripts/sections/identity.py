"""Identity card: neofetch-style readout beside a dotted-pixel telescope that slowly tracks a star."""
import math

from svgkit import MONO, THEMES, esc, frame, fx, glow, starfield

W, H = 1000, 430
PITCH = 7


def _dots(pts, r=2.2) -> str:
    return "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}"/>' for x, y in pts)


def _seg_dist(px, py, ax, ay, bx, by) -> float:
    vx, vy = bx - ax, by - ay
    t = max(0, min(1, ((px - ax) * vx + (py - ay) * vy) / (vx * vx + vy * vy)))
    return math.hypot(px - ax - t * vx, py - ay - t * vy)


def _grid(x0, y0, x1, y1, inside):
    pts, y = [], y0
    while y <= y1:
        x = x0
        while x <= x1:
            if inside(x, y):
                pts.append((x, y))
            x += PITCH
        y += PITCH
    return pts


def _telescope(c) -> str:
    """Tube drawn horizontally in local coords around pivot (0,0), then rotated by CSS to track."""
    tube = _grid(-112, -21, 154, 21, lambda x, y: (abs(y) <= 14 and -98 <= x <= 140) or
                 (abs(y) <= 21 and 126 <= x <= 154) or (abs(y) <= 7 and -112 <= x <= -98))
    finder = _grid(-28, -35, 56, -28, lambda x, y: True)
    band = [(x, y) for x, y in tube if 28 <= x <= 42]
    tube = [p for p in tube if p not in band]
    legs = _grid(-90, 0, 90, 168, lambda x, y: y > 20 and min(_seg_dist(x, y, 0, 21, ex, 168)
                                                             for ex in (-84, 0, 84)) < 4.5)
    mount = _grid(-21, 0, 21, 28, lambda x, y: True)
    return (f'<g transform="translate(190 210)">'
            f'<g fill="{c["dim"]}">{_dots(legs, 2)}</g><g fill="{c["text"]}">{_dots(mount)}</g>'
            f'<g class="tube"><g fill="{c["text"]}">{_dots(tube)}</g><g fill="{c["saffron"]}">{_dots(band)}</g>'
            f'<g fill="{c["cyan"]}">{_dots(finder, 1.8)}</g></g></g>')


def build(theme: str, data: dict) -> dict:
    c = THEMES[theme]
    e = data["education"]
    panel = "#0B1020" if theme == "dark" else "#FFFFFF"
    wins = sum(a["tier"] == "winner" for a in data["awards"])
    rows = [
        ("os", f'{e["degree"]} · {e["class_of"]}'),
        ("uptime", f'{e["year_label"]} · {e["years"]}'),
        ("focus", "multimodal AI · computer vision · space"),
        ("research", "cardio-risk XAI · UROP depth completion"),
        ("papers", f'{len(data["papers"])} IJIRT · 2026 · co-author'),
        ("wins", f"{wins} hackathon wins · HackerRank silver"),
        ("langs", " · ".join(data["stack"]["Languages"])),
        ("hobbies", f'piano · art & craft · chess {data["chess_elo"]} · stargazing'),
        ("status", "open to internships · AI/ML · CV · robotics"),
    ]
    x0 = 400
    body = [f'<defs>{glow(theme, "gs", c["saffron"], 3)}<clipPath id="sky"><rect x="16" y="52" width="356" '
            f'height="362" rx="12"/></clipPath></defs>',
            f'<rect width="{W}" height="{H}" rx="18" fill="{c["void"]}"/>',
            f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="none" stroke="{c["hairline"]}"/>',
            f'<rect x="1" y="1" width="{W - 2}" height="38" rx="18" fill="{panel}"/>',
            f'<rect x="1" y="26" width="{W - 2}" height="13" fill="{panel}"/>',
            "".join(f'<circle cx="{24 + i * 20}" cy="20" r="6" fill="{col}"/>'
                    for i, col in enumerate((c["red"], c["saffron"], c["cyan"]))),
            f'<text x="{W / 2}" y="25" text-anchor="middle" font-family="{MONO}" font-size="14" fill="{c["dim"]}">'
            f'neofetch — venky@srmist</text>',
            f'<rect x="16" y="52" width="356" height="362" rx="12" fill="{panel}"/>',
            f'<g clip-path="url(#sky)"><g fill="{c["star"]}" transform="translate(16 52)">'
            f'{starfield(356, 362, 60, 7)}</g>',
            f'<g id="scope">{_telescope(c)}</g>',
            f'<g class="tgt"{fx(theme, "gs")}><circle cx="318" cy="86" r="4" fill="{c["saffron"]}"/>'
            f'<path d="M318 70v8M318 94v8M302 86h8M326 86h8" stroke="{c["saffron"]}" stroke-width="1.5"/></g></g>',
            f'<text x="30" y="400" font-family="{MONO}" font-size="14" fill="{c["dim"]}">TRACKING · α 18h36m '
            f'δ +38°47′</text>']
    y = 76
    body.append(f'<text x="{x0}" y="{y}" font-family="{MONO}" font-size="20" font-weight="700" '
                f'fill="{c["saffron"]}">venky<tspan fill="{c["dim"]}">@</tspan>srmist</text>')
    body.append(f'<rect x="{x0}" y="{y + 10}" width="156" height="2" fill="{c["hairline"]}"/>')
    y += 42
    for k, v in rows:
        col = c["saffron"] if k == "status" else c["text"]
        body.append(f'<text x="{x0}" y="{y}" font-family="{MONO}" font-size="16" fill="{col}">'
                    f'<tspan fill="{c["cyan"]}" font-weight="700">{k}</tspan><tspan x="{x0 + 104}">{esc(v)}'
                    f'</tspan></text>')
        y += 29
    pal = (c["red"], c["saffron"], "#F2C94C", "#7FD48A", c["cyan"], "#4C8DFF", c["violet"], c["text"])
    body.append("".join(f'<rect x="{x0 + i * 30}" y="{y - 6}" width="26" height="14" rx="3" fill="{p}"/>'
                        for i, p in enumerate(pal)))
    body.append(f'<rect class="cur" x="{x0 + 250}" y="{y - 8}" width="10" height="18" fill="{c["saffron"]}"/>')
    css = ".tube{transform:rotate(-34deg)}"
    motion = (".tube{animation:trk 26s ease-in-out infinite alternate}"
              "@keyframes trk{from{transform:rotate(-40deg)}to{transform:rotate(-28deg)}}"
              ".tgt{animation:tg 2s ease-in-out infinite}@keyframes tg{50%{opacity:.35}}"
              ".cur{animation:cu 1s steps(1) infinite}@keyframes cu{50%{opacity:0}}"
              ".st1{animation:tw 4s ease-in-out infinite}@keyframes tw{50%{opacity:.2}}")
    title = (f"neofetch card for venky@srmist: {e['degree']}, {e['class_of']}; papers: {len(data['papers'])} IJIRT "
             f"(co-author); hobbies piano, art and craft, chess, stargazing; status: open to internships. A dotted "
             f"telescope slowly tracks a star.")
    return {"neofetch/neofetch": frame(W, H, "".join(body), css, motion, title)}
