"""Mission Log dossiers: one card per project with status chip, objective, mini visualization, metric, tech."""
import math
import textwrap

from sections.patches import GLYPHS
from svgkit import MONO, SANS, THEMES, esc, frame, hud_corners

W, H = 490, 300
VX, VY, VW, VH = 24, 168, 276, 84  # viz box


def status(p: dict) -> str:
    return "CLASSIFIED" if p.get("classified") else "LIVE" if p.get("live") else "OPEN SOURCE"


def _viz(glyph: str, c: dict) -> str:
    x0, y0, x1, y1 = VX + 10, VY + 8, VX + VW - 10, VY + VH - 10
    lab = lambda x, y, t, col=c["dim"], a="start": (f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="{MONO}" '
                                                     f'font-size="12" fill="{col}">{esc(t)}</text>')
    if glyph == "wave":  # false alarms: usual vs corrected, nominal 5% line
        base, top = y1 - 4, y0 + 6
        h1, h2 = (base - top), (base - top) * 3.8 / 32.0
        nom = base - (base - top) * 5 / 32
        return (f'<rect class="gr" x="{x0 + 30}" y="{base - h1:.0f}" width="60" height="{h1:.0f}" fill="{c["red"]}" '
                f'opacity=".85"/><rect class="gr" x="{x0 + 150}" y="{base - h2:.0f}" width="60" height="{h2:.0f}" '
                f'fill="{c["cyan"]}"/><path d="M{x0} {nom:.0f}H{x1}" stroke="{c["saffron"]}" stroke-dasharray="4 4"/>'
                + lab(x1, nom - 4, "5% nominal", c["saffron"], "end")
                + lab(x0 + 60, base + 13, "usual 32.0%", c["dim"], "middle")
                + lab(x0 + 180, base + 13, "corrected 3.8%", c["dim"], "middle"))
    if glyph == "qubit":  # drifting telemetry with detector flags
        pts = [(x0 + i * 4, (y0 + y1) / 2 + 9 * math.sin(i / 2.3) - (i > 34) * (i - 34) * .9)
               for i in range((x1 - x0) // 4)]
        d = "M" + " L".join(f"{x:.0f} {y:.1f}" for x, y in pts)
        flags = "".join(f'<path d="M{x0 + i * 4} {y0}V{y1}" stroke="{c["red"]}" stroke-dasharray="2 3"/>'
                        f'<circle cx="{x0 + i * 4}" cy="{y0 + 2}" r="3" fill="{c["red"]}" class="flag"/>'
                        for i in (36, 52))
        return (f'<path d="{d}" fill="none" stroke="{c["violet"]}" stroke-width="2" class="trace"/>{flags}'
                + lab(x0, y1 + 8, "telemetry stream", c["dim"]) + lab(x1, y1 + 8, "drift flagged", c["red"], "end"))
    if glyph == "wheel":  # forecast with band
        n = 30
        f = lambda i: (y0 + y1) / 2 - 16 * math.sin(i / 4.2) - 6 * math.sin(i / 1.7)
        xs = [x0 + i * (x1 - x0) / (n - 1) for i in range(n)]
        up = " L".join(f"{xs[i]:.0f} {f(i) - 6 - i * .35:.1f}" for i in range(n // 2, n))
        dn = " L".join(f"{xs[i]:.0f} {f(i) + 6 + i * .35:.1f}" for i in reversed(range(n // 2, n)))
        line = "M" + " L".join(f"{xs[i]:.0f} {f(i):.1f}" for i in range(n))
        dots = "".join(f'<circle cx="{xs[i]:.0f}" cy="{f(i) + (3 if i % 3 else -3):.1f}" r="2" fill="{c["text"]}"/>'
                       for i in range(0, n // 2, 2))
        return (f'<path d="M{up} L{dn}Z" fill="{c["cyan"]}" opacity=".2"/><path d="{line}" fill="none" '
                f'stroke="{c["cyan"]}" stroke-width="2" class="trace"/>{dots}<path d="M{xs[n // 2]:.0f} {y0}V{y1}" '
                f'stroke="{c["saffron"]}" stroke-dasharray="3 3"/>' + lab(xs[n // 2] - 6, y0 + 8, "now", c["saffron"], "end")
                + lab(x1, y1 + 8, "forecast ± band", c["dim"], "end"))
    if glyph == "shield":  # two sites, VLANs, IPsec tunnel, isolated IoT
        a, b = (x0 + 40, (y0 + y1) / 2), (x1 - 40, (y0 + y1) / 2)
        node = lambda x, y, col: f'<rect x="{x - 7}" y="{y - 7}" width="14" height="14" rx="3" fill="{col}"/>'
        leafs = "".join(f'<path d="M{a[0]} {a[1]}L{a[0] - 30} {a[1] + dy}" stroke="{c["dim"]}"/>'
                        + node(a[0] - 30, a[1] + dy, c["cyan"]) for dy in (-24, 0, 24))
        leafs += "".join(f'<path d="M{b[0]} {b[1]}L{b[0] + 30} {b[1] + dy}" stroke="{c["dim"]}"/>'
                         + node(b[0] + 30, b[1] + dy, c["violet"]) for dy in (-24, 24))
        iot = (b[0] - 10, b[1] + 30)
        return (leafs + f'<path class="tun" d="M{a[0]} {a[1]}H{b[0]}" stroke="{c["saffron"]}" stroke-width="2.4" '
                f'stroke-dasharray="6 5"/>' + node(*a, c["saffron"]) + node(*b, c["saffron"])
                + f'<path d="M{b[0]} {b[1]}L{iot[0]} {iot[1]}" stroke="{c["red"]}" stroke-dasharray="2 3"/>'
                + node(*iot, c["red"]) + lab((a[0] + b[0]) / 2, a[1] - 8, "IPsec", c["saffron"], "middle")
                + lab(iot[0] - 12, iot[1] + 4, "IoT", c["red"], "end"))
    if glyph == "leaf":  # leaf scan + ring gauge
        cx, cy, r = x1 - 46, (y0 + y1) / 2, 30
        circ = 2 * math.pi * r
        return (f'<g transform="translate({x0 + 70} {(y0 + y1) / 2}) scale(1.3)" fill="none" stroke="{c["text"]}" '
                f'stroke-width="1.4"><path d="M-20 20C-22 -6 -4 -22 22 -22C22 4 6 22 -20 20Z" fill="{c["cyan"]}" '
                f'fill-opacity=".12"/><path d="M-20 20L12 -12M-8 8l-6-8M2 -2l-4-10M2 -2l10 4"/>'
                f'<circle cx="6" cy="-4" r="3" fill="{c["red"]}" stroke="none"/>'
                f'<path class="scan" d="M-26 -6H26" stroke="{c["cyan"]}" stroke-width="2"/></g>'
                f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{c["hairline"]}" stroke-width="7"/>'
                f'<circle class="ring" cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{c["cyan"]}" stroke-width="7" '
                f'stroke-dasharray="{circ * .92:.1f} {circ:.1f}" transform="rotate(-90 {cx} {cy})" '
                f'stroke-linecap="round"/><text x="{cx}" y="{cy + 6}" text-anchor="middle" font-family="{MONO}" '
                f'font-size="16" font-weight="700" fill="{c["text"]}">92%</text>')
    # gauge -> ROC curve
    s = min(x1 - x0, y1 - y0) + 6
    rx, ry = x0 + 20, y1
    curve = "M" + " L".join(f"{rx + s * t:.1f} {ry - s * (1 - (1 - t) ** 3.2):.1f}"
                            for t in [i / 20 for i in range(21)])
    return (f'<path d="M{rx} {ry}H{rx + s}V{ry - s}H{rx}Z" fill="none" stroke="{c["hairline"]}"/>'
            f'<path d="{curve} L{rx + s} {ry}Z" fill="{c["saffron"]}" opacity=".18"/>'
            f'<path d="{curve}" fill="none" stroke="{c["saffron"]}" stroke-width="2" class="trace"/>'
            f'<path d="M{rx} {ry}L{rx + s} {ry - s}" stroke="{c["dim"]}" stroke-dasharray="3 3"/>'
            + lab(rx + s + 14, ry - s / 2, "AUC 0.88", c["saffron"]) + lab(rx + s + 14, ry - s / 2 + 18, "ROC", c["dim"]))


def _card(p: dict, i: int, theme: str) -> str:
    c = THEMES[theme]
    panel = "#0B1020" if theme == "dark" else "#FFFFFF"
    st = status(p)
    stc = {"LIVE": c["cyan"], "OPEN SOURCE": c["violet"], "CLASSIFIED": c["red"]}[st]
    accent = c[("saffron", "violet", "cyan", "cyan", "saffron", "violet")[i]]
    body = [f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="14" fill="{panel}" stroke="{c["hairline"]}"/>',
            hud_corners(8, 8, W - 16, H - 16, 12, "hc"),
            f'<circle cx="58" cy="58" r="36" fill="none" stroke="{accent}" stroke-opacity=".5" '
            f'stroke-dasharray="1 4"/><g transform="translate(58 58) scale(1.05)" fill="none" stroke="{c["text"]}" '
            f'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{GLYPHS[p["glyph"]]}</g>',
            f'<text x="108" y="38" font-family="{MONO}" font-size="14" font-weight="700" letter-spacing="2" '
            f'fill="{accent}">{esc(p["id"])}</text>',
            f'<text x="108" y="58" font-family="{MONO}" font-size="12" letter-spacing="1" fill="{c["dim"]}">'
            f'{esc(p["kind"].upper())}</text>',
            f'<text x="108" y="88" font-family="{SANS}" font-size="24" font-weight="800" fill="{c["text"]}">'
            f'{esc(p["name"].upper())}</text>']
    cw = len(st) * 8 + 34
    body.append(f'<rect x="{W - 22 - cw}" y="22" width="{cw}" height="24" rx="12" fill="{stc}" fill-opacity=".14" '
                f'stroke="{stc}"/><circle class="led" cx="{W - 22 - cw + 13}" cy="34" r="4" fill="{stc}"/>'
                f'<text x="{W - 22 - cw + 24}" y="39" font-family="{MONO}" font-size="12" font-weight="700" '
                f'fill="{stc}">{st}</text>')
    body.append(f'<text x="24" y="122" font-family="{MONO}" font-size="12" letter-spacing="2" fill="{c["dim"]}">'
                f'OBJECTIVE</text>')
    for j, line in enumerate(textwrap.wrap(p["question"], 48)[:2]):
        body.append(f'<text x="24" y="{142 + j * 19}" font-family="{SANS}" font-size="15" fill="{c["text"]}">'
                    f'{esc(line)}</text>')
    body.append(f'<rect x="{VX}" y="{VY}" width="{VW}" height="{VH + 6}" rx="8" fill="{c["void"]}" '
                f'stroke="{c["hairline"]}"/><g id="viz-{p["glyph"]}">{_viz(p["glyph"], c)}</g>')
    mx = VX + VW + 16
    body.append(f'<text x="{mx}" y="{VY + 12}" font-family="{MONO}" font-size="12" letter-spacing="2" '
                f'fill="{c["dim"]}">RESULT</text>')
    for j, line in enumerate(textwrap.wrap(p["metric"], 15)[:3]):
        body.append(f'<text x="{mx}" y="{VY + 36 + j * 22}" font-family="{MONO}" font-size="16" font-weight="700" '
                    f'fill="{accent}">{esc(line)}</text>')
    x = 24
    for t in p["tech"].split(" · "):
        w = len(t) * 7.4 + 18
        if x + w > W - 24:
            break
        body.append(f'<rect x="{x}" y="{H - 34}" width="{w:.0f}" height="22" rx="11" fill="none" '
                    f'stroke="{c["hairline"]}"/><text x="{x + 9}" y="{H - 19}" font-family="{MONO}" font-size="12" '
                    f'fill="{c["dim"]}">{esc(t)}</text>')
        x += w + 8
    css = f".hc{{stroke:{c['dim']};stroke-width:1.2}}"
    motion = (".led{animation:bl 1.4s steps(1) infinite}@keyframes bl{50%{opacity:.15}}"
              ".gr{transform-box:fill-box;transform-origin:50% 100%;animation:gr 5s ease-out infinite}"
              "@keyframes gr{0%{transform:scaleY(0)}30%,100%{transform:scaleY(1)}}"
              ".trace{stroke-dasharray:900;animation:tr 6s linear infinite}@keyframes tr{from{stroke-dashoffset:900}"
              "60%,to{stroke-dashoffset:0}}"
              ".flag{animation:bl 1s steps(1) infinite}"
              ".tun{animation:tu 1.2s linear infinite}@keyframes tu{to{stroke-dashoffset:-22}}"
              ".scan{animation:sc 2.4s ease-in-out infinite alternate}@keyframes sc{from{transform:translateY(-14px)}"
              "to{transform:translateY(16px)}}"
              ".ring{animation:rg 5s ease-out infinite}@keyframes rg{0%{stroke-dasharray:0 999}40%,100%{}}")
    title = f'{p["id"]} {p["name"]} ({st}): {p["question"]} Result: {p["metric"]}. {p["tech"]}.'
    return frame(W, H, "".join(body), css, motion, title)


def build(theme: str, data: dict) -> dict:
    return {f"dossier/{p['id'].lower()}": _card(p, i, theme) for i, p in enumerate(data["projects"])}
