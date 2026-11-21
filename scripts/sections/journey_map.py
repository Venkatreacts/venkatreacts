"""The observer's map: a parchment chart of the journey, footprints walking stop to stop."""
import math

from svgkit import MONO, SERIF, esc, frame

W, H = 1000, 380
PTS = [(90, 250), (250, 150), (420, 270), (590, 140), (740, 260), (860, 160)]
PER_SEG = 6


def build(theme: str, data: dict) -> dict:
    paper, ink, accent = (("#EAD9B0", "#4A3520", "#8C2F1B") if theme == "light"
                          else ("#2A2117", "#E2CFA2", "#E07A4F"))
    stops = data["journey"]
    pts = PTS[:len(stops)]
    body = [
        f'<defs><radialGradient id="age" cx="50%" cy="50%" r="75%"><stop offset=".6" stop-color="{paper}"/>'
        f'<stop offset="1" stop-color="{"#000" if theme == "dark" else ink}" stop-opacity="{".45" if theme == "dark" else ".25"}"/></radialGradient></defs>',
        f'<rect width="{W}" height="{H}" rx="14" fill="{paper}"/>',
        f'<rect width="{W}" height="{H}" rx="14" fill="url(#age)"/>',
        f'<rect x="10" y="10" width="{W - 20}" height="{H - 20}" rx="8" fill="none" stroke="{ink}" '
        f'stroke-opacity=".5" stroke-dasharray="1 4"/>',
        f'<text x="40" y="52" font-family="{SERIF}" font-size="22" letter-spacing="5" fill="{ink}">'
        f"THE OBSERVER'S MAP</text>",
        f'<text x="40" y="78" font-family="{SERIF}" font-size="16" font-style="italic" fill="{ink}" '
        f'opacity=".85">I solemnly swear I am up to good code.</text>',
        f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{ink}" '
        f'stroke-opacity=".45" stroke-width="1.5" stroke-dasharray="6 6"/>',
        # compass rose
        f'<g transform="translate({W - 70} 70)" stroke="{ink}" fill="none" opacity=".7">'
        f'<circle r="22"/><path d="M0 -30L5 0L0 30L-5 0Z" fill="{accent}" stroke="none"/>'
        f'<path d="M-30 0H30"/></g>',
    ]
    prints, k = [], 0
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
        nx, ny = -(y2 - y1), x2 - x1
        ln = math.hypot(nx, ny)
        nx, ny = nx / ln * 6, ny / ln * 6
        for s in range(1, PER_SEG + 1):
            t = s / (PER_SEG + 1)
            side = 1 if s % 2 else -1
            px, py = x1 + (x2 - x1) * t + nx * side, y1 + (y2 - y1) * t + ny * side
            prints.append(f'<g class="fp" style="animation-delay:{k * 0.32:.2f}s" '
                          f'transform="translate({px:.1f} {py:.1f}) rotate({ang + 90:.0f})">'
                          f'<ellipse rx="3.2" ry="5" fill="{ink}"/><circle cy="-7" r="2" fill="{ink}"/></g>')
            k += 1
    body.append(f'<g class="steps">{"".join(prints)}</g>')
    for i, (s, (x, y)) in enumerate(zip(stops, pts)):
        up = y < 200
        ly = y - 22 if up else y + 34
        body.append(
            f'<g class="stop" data-label="{esc(s["label"])}"><circle cx="{x}" cy="{y}" r="8" fill="{paper}" '
            f'stroke="{accent}" stroke-width="2.5"/><circle cx="{x}" cy="{y}" r="3" fill="{accent}"/></g>'
            f'<text x="{x}" y="{ly}" text-anchor="middle" font-family="{SERIF}" font-size="17" '
            f'font-style="italic" font-weight="700" fill="{ink}">{esc(s["label"])}</text>'
            f'<text x="{x}" y="{ly + (-20 if up else 20)}" text-anchor="middle" font-family="{MONO}" '
            f'font-size="14" fill="{accent}">{esc(s["when"])}</text>'
        )
    motion = (f".fp{{animation:fp {k * 0.32 + 3:.1f}s linear infinite backwards}}"
              "@keyframes fp{0%{opacity:0}3%{opacity:1}30%{opacity:1}45%,100%{opacity:.08}}")
    title = "Journey map: " + " → ".join(f'{s["when"]} {s["label"]}' for s in stops)
    return {"eggs/map": frame(W, H, "".join(body), "", motion, title)}
