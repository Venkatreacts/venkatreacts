"""Hero: night launch from PAD 9¾, countdown, liftoff, name resolves from the starfield."""
import dotfont
from svgkit import MONO, THEMES, esc, frame, glow, fx, starfield, dot_grid

W, H = 1000, 380


def _rocket(c) -> str:
    # original three-stage launcher silhouette, nose at y=0, base at y=150 (local coords)
    return (
        f'<path fill="{c["text"]}" d="M0 0C9 14 12 30 12 44V128H-12V44C-12 30 -9 14 0 0Z"/>'
        f'<rect x="-12" y="58" width="24" height="5" fill="{c["saffron"]}"/>'
        f'<rect x="-12" y="96" width="24" height="3" fill="{c["dim"]}"/>'
        f'<path fill="{c["dim"]}" d="M-12 70h-9a4 4 0 0 0-4 4v52h13zM12 70h9a4 4 0 0 1 4 4v52H12z"/>'
        f'<path fill="{c["text"]}" d="M-25 126l-7 18h13zM25 126l7 18H19zM-8 128l-4 16h24l-4-16z"/>'
    )


def build(theme: str, data: dict) -> dict:
    c = THEMES[theme]
    cx_r, base = 190, 318  # rocket centre x, pad top y
    body = [
        f'<defs>{glow(theme, "gl", c["saffron"], 3)}{glow(theme, "gc", c["cyan"], 2)}'
        f'<radialGradient id="flame" cx="50%" cy="0%" r="100%"><stop offset="0" stop-color="#FFF4D6"/>'
        f'<stop offset=".35" stop-color="{c["saffron"]}"/><stop offset="1" stop-color="{c["saffron"]}" '
        f'stop-opacity="0"/></radialGradient>'
        f'<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["void"]}"/>'
        f'<stop offset="1" stop-color="{c["panel"]}"/></linearGradient></defs>',
        f'<rect width="{W}" height="{H}" rx="18" fill="url(#sky)"/>',
        f'<g fill="{c["star"]}">{starfield(W, 300, 140, 42)}</g>',
        # orbit with a satellite
        f'<g transform="translate(640 150) scale(1 .28)"><circle r="300" fill="none" stroke="{c["hairline"]}" '
        f'stroke-dasharray="2 6"/><g class="orb"><circle cx="300" cy="0" r="5" fill="{c["cyan"]}"'
        f'{fx(theme, "gc")}/></g></g>',
        dot_grid(0, base + 14, W, H - base - 20, 8, 1.2, "ground"),
        f'<rect x="0" y="{base + 6}" width="{W}" height="1" fill="{c["hairline"]}"/>',
    ]
    # gantry
    g = [f'<g stroke="{c["dim"]}" stroke-width="2" fill="none">'
         f'<path d="M{cx_r - 58} {base}V{base - 168}M{cx_r - 40} {base}V{base - 168}"/>']
    for y in range(base, base - 168, -21):
        g.append(f'<path d="M{cx_r - 58} {y}L{cx_r - 40} {y - 21}M{cx_r - 40} {y}L{cx_r - 58} {y - 21}"/>')
    g.append(f'<path d="M{cx_r - 40} {base - 120}H{cx_r - 14}M{cx_r - 40} {base - 80}H{cx_r - 14}"/></g>')
    g.append(f'<rect x="{cx_r - 70}" y="{base}" width="140" height="8" fill="{c["hairline"]}"/>')
    pad, _ = dotfont.render("PAD 9¾", cx_r - 52, base + 22, 2.6, 1, "pad")
    g.append(f'<g fill="{c["saffron"]}" aria-label="PAD 9¾">{pad}</g>')
    body += g
    # rocket + flame
    body.append(
        f'<g class="rk"><g transform="translate({cx_r} {base - 152})">'
        f'<ellipse class="flm" cx="0" cy="168" rx="16" ry="40" fill="url(#flame)"{fx(theme, "gl")}/>'
        f'{_rocket(c)}</g></g>'
    )
    # exhaust smoke particles
    sm = "".join(f'<circle class="sm sm{i}" cx="{cx_r + (i - 4) * 9}" cy="{base + 2}" r="{6 + i % 3 * 3}"/>'
                 for i in range(9))
    body.append(f'<g fill="{c["dim"]}" opacity=".5">{sm}</g>')
    # countdown (top-left HUD)
    body.append(f'<text x="40" y="44" font-family="{MONO}" font-size="14" fill="{c["dim"]}" '
                f'letter-spacing="2">MISSION VNK · 13.08°N 80.27°E · STATUS <tspan fill="{c["saffron"]}">GO'
                f'</tspan></text>')
    for i, label in enumerate(("T-3", "T-2", "T-1", "T-0")):
        g_, _ = dotfont.render(label, 40, 64, 4, 1.6, f"cd c{3 - i}")
        body.append(f'<g fill="{c["saffron"]}" aria-label="{label}"{fx(theme, "gl")}>{g_}</g>')
    # name + subtitle
    name = data["name"].upper()
    pitch = 5.4
    nw = dotfont.width(name, pitch)
    nx = 960 - nw
    ng, _ = dotfont.render(name, nx, 128, pitch, 2.1, "t-name")
    body.append(f'<g fill="{c["text"]}" aria-label="{esc(data["name"])}">{ng}</g>')
    body.append(f'<rect x="{nx}" y="182" width="{nw:.0f}" height="2" fill="{c["saffron"]}"/>')
    body.append(f'<clipPath id="typ"><rect class="typ" x="{nx}" y="196" width="{nw:.0f}" height="34"/></clipPath>')
    body.append(f'<text clip-path="url(#typ)" x="{nx}" y="220" font-family="{MONO}" font-size="20" '
                f'fill="{c["cyan"]}" letter-spacing="1">{esc(data["tagline"])}<tspan class="cur">▍</tspan></text>')
    body.append(f'<text x="{nx}" y="256" font-family="{MONO}" font-size="15" fill="{c["dim"]}">'
                f'{esc(data["education"]["degree"])} · {esc(data["education"]["class_of"])} · '
                f'{esc(data["location"])}</text>')

    css = (".cd{opacity:0}.c0{opacity:1}.ground circle{fill:%s}.st{opacity:.75}" % c["hairline"]
           + ".flm{opacity:0}.sm{opacity:0}")
    motion = (
        ".st1{animation:tw 4s ease-in-out infinite}.st2{animation:tw 6s ease-in-out infinite 1s}"
        "@keyframes tw{50%{opacity:.15}}"
        ".orb{animation:spin 24s linear infinite}@keyframes spin{to{transform:rotate(360deg)}}"
        ".c3{animation:c3 14s infinite}.c2{animation:c2 14s infinite}.c1{animation:c1 14s infinite}"
        ".c0{animation:c0 14s infinite}"
        "@keyframes c3{0%,6.9%{opacity:1}7%,100%{opacity:0}}"
        "@keyframes c2{0%,6.9%{opacity:0}7%,13.9%{opacity:1}14%,100%{opacity:0}}"
        "@keyframes c1{0%,13.9%{opacity:0}14%,20.9%{opacity:1}21%,100%{opacity:0}}"
        "@keyframes c0{0%,20.9%{opacity:0}21%,100%{opacity:1}}"
        ".rk{animation:rk 14s cubic-bezier(.55,0,.8,.4) infinite}"
        "@keyframes rk{0%,21%{transform:translateY(0);opacity:1}46%{transform:translateY(-480px);opacity:1}"
        "46.1%,95%{transform:translateY(0);opacity:0}100%{opacity:1}}"
        ".flm{animation:flm 14s infinite;transform-box:fill-box;transform-origin:50% 0}"
        "@keyframes flm{0%,17%{opacity:0;transform:scaleY(.2)}21%{opacity:1;transform:scaleY(1)}"
        "30%{transform:scaleY(1.4)}46%{opacity:1;transform:scaleY(1.6)}47%,100%{opacity:0}}"
        ".sm{animation:sm 14s ease-out infinite}"
        + "".join(f".sm{i}{{animation-delay:{i * 0.08:.2f}s}}" for i in range(9))
        + "@keyframes sm{0%,19%{opacity:0;transform:translate(0,0) scale(.4)}"
        "24%{opacity:.9}50%{opacity:0;transform:translate(0,-26px) scale(2.4)}100%{opacity:0}}"
        ".t-name{animation:nm 14s infinite}@keyframes nm{0%,40%{opacity:0;filter:blur(3px)}"
        "58%,100%{opacity:1;filter:none}}"
        ".typ{animation:typ 14s steps(32) infinite}@keyframes typ{0%,58%{width:0}78%,100%{width:"
        + f"{nw:.0f}px" + "}}"
        ".cur{animation:cur 1s steps(1) infinite}@keyframes cur{50%{opacity:0}}"
    )
    title = f'{data["name"]}: {data["tagline"]}. A rocket lifts off from launch pad 9¾.'
    return {"hero/hero": frame(W, H, "".join(body), css, motion, title)}
