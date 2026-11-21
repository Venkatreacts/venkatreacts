"""Publications: three journal-style cards for the co-authored IJIRT papers."""
import math
import textwrap

from svgkit import MONO, SERIF, THEMES, esc, frame

W, H = 490, 270
CX, CY, CW, CH = 330, 150, 136, 70  # chart box


def _chart(kind: str, c: dict) -> str:
    x0, y0, x1, y1 = CX, CY, CX + CW, CY + CH
    if kind == "bars":  # six robot archetypes
        hs = (.55, .9, .4, .75, .62, .3)
        bw = CW / len(hs) - 6
        return "".join(f'<rect class="gr" x="{x0 + i * (bw + 6):.0f}" y="{y1 - h * CH:.0f}" width="{bw:.0f}" '
                       f'height="{h * CH:.0f}" rx="2" fill="{(c["saffron"], c["cyan"], c["violet"])[i % 3]}"/>'
                       for i, h in enumerate(hs))
    if kind == "curve":  # validation accuracy climbing to 99.71%
        d = "M" + " L".join(f"{x0 + t * CW:.1f} {y1 - CH * (1 - math.exp(-5 * t)) * .97:.1f}"
                            for t in [i / 24 for i in range(25)])
        return (f'<path d="M{x0} {y0 + 2}H{x1}" stroke="{c["hairline"]}" stroke-dasharray="3 3"/>'
                f'<path class="trace" d="{d}" fill="none" stroke="{c["cyan"]}" stroke-width="2.2"/>')
    curve = "M" + " L".join(f"{x0 + CH * t:.1f} {y1 - CH * (1 - (1 - t) ** 4):.1f}" for t in [i / 20 for i in range(21)])
    return (f'<path d="M{x0} {y1}H{x0 + CH}V{y0}H{x0}Z" fill="none" stroke="{c["hairline"]}"/>'
            f'<path d="{curve} L{x0 + CH} {y1}Z" fill="{c["violet"]}" opacity=".2"/>'
            f'<path class="trace" d="{curve}" fill="none" stroke="{c["violet"]}" stroke-width="2.2"/>'
            f'<path d="M{x0} {y1}L{x0 + CH} {y0}" stroke="{c["dim"]}" stroke-dasharray="3 3"/>')


def _card(p: dict, journal: str, theme: str) -> str:
    c = THEMES[theme]
    paper = "#0E1326" if theme == "dark" else "#FFFDF7"
    body = [f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="10" fill="{paper}" stroke="{c["hairline"]}"/>',
            f'<rect x="1" y="1" width="{W - 2}" height="34" rx="10" fill="{c["saffron"]}" fill-opacity=".12"/>',
            f'<text x="20" y="23" font-family="{MONO}" font-size="12" letter-spacing="1.5" fill="{c["saffron"]}">'
            f'{esc(journal.upper())}</text>',
            f'<text x="{W - 20}" y="23" text-anchor="end" font-family="{MONO}" font-size="12" fill="{c["dim"]}">'
            f'IJIRT{p["id"]}</text>']
    for j, line in enumerate(textwrap.wrap(p["title"], 40)[:3]):
        body.append(f'<text x="20" y="{66 + j * 24}" font-family="{SERIF}" font-size="19" font-weight="700" '
                    f'fill="{c["text"]}">{esc(line)}</text>')
    body.append(f'<path d="M20 {CY - 14}H{W - 20}" stroke="{c["hairline"]}"/>')
    body.append(f'<text x="20" y="{CY + 8}" font-family="{MONO}" font-size="12" letter-spacing="2" '
                f'fill="{c["dim"]}">DATA</text><text x="20" y="{CY + 28}" font-family="{MONO}" font-size="14" '
                f'fill="{c["text"]}">{esc(p["data"])}</text>')
    body.append(f'<text x="20" y="{CY + 60}" font-family="{MONO}" font-size="26" font-weight="800" '
                f'fill="{c["saffron"]}">{esc(p["metric"])}</text>')
    body.append(f'<text x="20" y="{CY + 84}" font-family="{MONO}" font-size="12" fill="{c["dim"]}">'
                f'{esc(p["extra"])}</text>')
    body.append(f'<g id="chart">{_chart(p["chart"], c)}</g>')
    body.append(f'<text x="{W - 20}" y="{H - 14}" text-anchor="end" font-family="{MONO}" font-size="12" '
                f'letter-spacing="1" fill="{c["cyan"]}">CO-AUTHOR · PDF ↗</text>')
    motion = (".gr{transform-box:fill-box;transform-origin:50% 100%;animation:gr 5s ease-out infinite}"
              "@keyframes gr{0%{transform:scaleY(0)}30%,100%{transform:scaleY(1)}}"
              ".trace{stroke-dasharray:400;animation:tr 5s linear infinite}@keyframes tr{from{stroke-dashoffset:400}"
              "50%,to{stroke-dashoffset:0}}")
    title = f'{journal}, IJIRT{p["id"]}: {p["title"]}. {p["data"]}. {p["metric_long"]}. {p["extra"]}. Co-author.'
    return frame(W, H, "".join(body), "", motion, title)


def build(theme: str, data: dict) -> dict:
    return {f"papers/ijirt-{p['id']}": _card(p, data["journal"], theme) for p in data["papers"]}
