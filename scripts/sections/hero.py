"""Hero v2 "Launch Complex": orbiter stack on PAD 9¾, service tower, dome colony, rover, station, satellites.

Sequence (16 s loop): countdown -> crew arm swings away -> ignition -> stack clears the tower -> name resolves.
"""
import dotfont
from svgkit import MONO, THEMES, esc, frame, fx, glow, starfield

W, H = 1000, 480
CX, BASE = 205, 404  # stack centre x, pad deck y
T = 16  # loop seconds


def _pal(theme: str) -> dict:
    d = theme == "dark"
    return dict(white="#E9EDF4" if d else "#FFFFFF", line="#2A3557" if d else "#2B3145",
                tank="#B9601F" if d else "#C9692A", tank2="#D98443" if d else "#E38F4E",
                rcc="#3A3F4D" if d else "#4A4F5E", glass="#0E1428",
                steel="#56627F" if d else "#7C8499", rego="#141A2C" if d else "#E8E2D4")


def _booster(x: float, p: dict) -> str:
    """Solid rocket booster, centre x, foot at y=0 (local), segment joints + nose + nozzle."""
    w, top = 14, -214
    joints = "".join(f'<path d="M{x - w / 2} {y}h{w}" stroke="{p["line"]}" stroke-width=".8"/>'
                     for y in range(-184, -10, 34))
    return (f'<path d="M{x - w / 2} 0V{top}Q{x - w / 2} {top - 18} {x} {top - 24}Q{x + w / 2} {top - 18} '
            f'{x + w / 2} {top}V0z" fill="{p["white"]}" stroke="{p["line"]}"/>'
            f'<rect x="{x - w / 2}" y="{top + 6}" width="{w}" height="4" fill="{p["rcc"]}"/>'
            f'<path d="M{x - 5} 0l-3 11h16l-3-11z" fill="{p["steel"]}" stroke="{p["line"]}" stroke-width=".8"/>'
            + joints)


def _tank(p: dict) -> str:
    return (f'<path d="M-17 -20V-226Q-17 -250 0 -266Q17 -250 17 -226V-20z" fill="url(#foam)" stroke="{p["line"]}"/>'
            f'<path d="M-17 -226Q-17 -250 0 -266Q17 -250 17 -226" fill="none" stroke="{p["tank2"]}" '
            f'stroke-width="2" opacity=".7"/>'
            + "".join(f'<path d="M-17 {y}h34" stroke="{p["tank2"]}" stroke-width=".7" opacity=".6"/>'
                      for y in (-196, -150, -118, -70))
            + f'<path d="M-4 -230v-34" stroke="{p["steel"]}" stroke-width="1.4"/>')


def _orbiter(p: dict) -> str:
    """Planform view: nose up, delta wings, black leading edges, OMS pods, tile grid, windows."""
    body = ("M0 -206C7 -204 10 -192 10 -176V-118L44 -58V-42H10L13 -34H-13L-10 -42H-44V-58L-10 -118V-176"
            "C-10 -192 -7 -204 0 -206Z")
    tiles = "".join(f'<path d="M-40 {y}H40" />' for y in range(-110, -44, 6)) + "".join(
        f'<path d="M{x} -120V-42"/>' for x in range(-40, 41, 6))
    return (f'<clipPath id="orbc"><path d="{body}"/></clipPath>'
            f'<path d="{body}" fill="{p["white"]}" stroke="{p["line"]}"/>'
            f'<g clip-path="url(#orbc)" stroke="{p["line"]}" stroke-width=".35" opacity=".45">{tiles}</g>'
            f'<path d="M-10 -118L-44 -58V-52L-10 -110zM10 -118L44 -58V-52L10 -110z" fill="{p["rcc"]}"/>'
            f'<path d="M0 -206C7 -204 10 -192 10 -184H-10C-10 -192 -7 -204 0 -206z" fill="{p["rcc"]}"/>'
            f'<path d="M-6 -180h12l-1 5h-10z" fill="{p["glass"]}"/>'
            f'<path d="M-6 -173h4v3h-4zM2 -173h4v3h-4z" fill="{p["glass"]}"/>'
            f'<path d="M0 -168V-62" stroke="{p["line"]}" stroke-width=".7"/>'
            f'<path d="M-10 -66q-5 0-5 8v16h5zM10 -66q5 0 5 8v16h-5z" fill="{p["white"]}" stroke="{p["line"]}"/>'
            f'<path d="M-1.6 -100h3.2V-40h-3.2z" fill="{p["rcc"]}"/>'
            f'<path d="M-7 -34l-2 6h6l-1-6zM-1.5 -34l-1.5 7h6l-1.5-7zM4 -34l-1 6h6l-2-6z" fill="{p["steel"]}"/>')


def _stack(c: dict, p: dict, theme: str) -> str:
    fl = lambda x, w, h, cls: (f'<ellipse class="flm {cls}" cx="{x}" cy="{h * .55:.0f}" rx="{w}" ry="{h}" '
                               f'fill="url(#flame)"{fx(theme, "gl")}/>')
    flames = fl(-27, 9, 48, "f1") + fl(27, 9, 48, "f2") + fl(0, 6, 30, "f3")
    return (f'<g id="stack" class="rk" transform="translate({CX} {BASE - 12})">{flames}'
            f'<g id="tank">{_tank(p)}</g><g id="boosters">{_booster(-27, p)}{_booster(27, p)}</g>'
            f'<g id="orbiter">{_orbiter(p)}</g></g>')


def _tower(c: dict, p: dict) -> str:
    x0, x1, top = CX - 92, CX - 62, BASE - 260
    lat = [f'<path d="M{x0} {BASE}V{top}M{x1} {BASE}V{top}"/>']
    for y in range(BASE, top, -24):
        lat.append(f'<path d="M{x0} {y}L{x1} {y - 24}M{x1} {y}L{x0} {y - 24}M{x0} {y}H{x1}"/>')
    arm_y = BASE - 196
    return (f'<g id="tower"><g stroke="{p["steel"]}" stroke-width="1.6" fill="none">{"".join(lat)}'
            f'<path d="M{x0 + 15} {top}V{top - 40}" stroke-width="1.2"/></g>'
            f'<circle class="beam" cx="{x0 + 15}" cy="{top - 42}" r="2.6" fill="{c["red"]}"/>'
            f'<rect x="{x0 - 8}" y="{BASE - 120}" width="18" height="10" fill="{p["steel"]}"/>'
            f'<g class="arm"><path d="M{x1} {arm_y}H{CX - 12}" stroke="{p["steel"]}" stroke-width="4"/>'
            f'<rect x="{CX - 20}" y="{arm_y - 7}" width="10" height="12" fill="{p["steel"]}"/></g></g>')


def _colony(c: dict, p: dict) -> str:
    out = ['<g id="colony">']
    for x, r, glowc in ((760, 34, c["cyan"]), (835, 24, c["saffron"]), (700, 20, c["violet"])):
        y = 404
        out.append(f'<path d="M{x - r} {y}A{r} {r} 0 0 1 {x + r} {y}z" fill="{glowc}" fill-opacity=".13" '
                   f'stroke="{glowc}" stroke-width="1.4" class="dome"/>'
                   f'<path d="M{x - r * .7:.1f} {y - r * .7:.1f}Q{x} {y - r * .35:.1f} {x + r * .7:.1f} '
                   f'{y - r * .7:.1f}M{x - r * .96:.1f} {y - r * .3:.1f}Q{x} {y} {x + r * .96:.1f} {y - r * .3:.1f}'
                   f'M{x} {y - r}V{y}M{x - r * .5:.1f} {y - r * .86:.1f}L{x - r * .3:.1f} {y}'
                   f'M{x + r * .5:.1f} {y - r * .86:.1f}L{x + r * .3:.1f} {y}" fill="none" stroke="{glowc}" '
                   f'stroke-width=".7" opacity=".7"/>')
    # habitat module linking domes, airlock tube
    out.append(f'<rect x="790" y="388" width="36" height="16" rx="8" fill="{p["white"]}" stroke="{p["line"]}"/>'
               f'<rect x="718" y="392" width="12" height="12" fill="{p["steel"]}"/>'
               + "".join(f'<circle cx="{796 + i * 8}" cy="396" r="1.6" fill="{c["saffron"]}"/>' for i in range(4)))
    # solar arrays
    for i, x in enumerate((870, 902, 934)):
        out.append(f'<g transform="translate({x} 392) skewX(-18)"><rect x="0" y="-22" width="24" height="16" '
                   f'fill="#1B2A52" stroke="{c["cyan"]}" stroke-width=".8"/><path d="M8 -22v16M16 -22v16M0 -14h24" '
                   f'stroke="{c["cyan"]}" stroke-width=".5"/></g><path d="M{x + 8} 386V404" stroke="{p["steel"]}" '
                   f'stroke-width="1.4"/>')
    # comm mast + dish
    out.append(f'<path d="M660 404V350" stroke="{p["steel"]}" stroke-width="1.6"/>'
               f'<path d="M648 356a14 14 0 0 0 22-10z" fill="{p["white"]}" stroke="{p["line"]}"/>'
               f'<circle class="blink b1" cx="660" cy="348" r="2.4" fill="{c["red"]}"/>'
               f'<circle class="blink b2" cx="760" cy="368" r="2.2" fill="{c["red"]}"/>'
               f'<circle class="blink b3" cx="958" cy="364" r="2.2" fill="{c["saffron"]}"/></g>')
    return "".join(out)


def _rover(c: dict, p: dict) -> str:
    wheel = lambda x: (f'<g transform="translate({x} 0)"><g class="whl"><circle r="6" fill="{p["rcc"]}" '
                       f'stroke="{p["steel"]}"/><path d="M-6 0h12M0 -6v12" stroke="{p["steel"]}" '
                       f'stroke-width="1"/></g></g>')
    return (f'<g id="rover" transform="translate(360 398)"><g class="drv">'
            f'<path d="M-30 -6L-14 -14H14L30 -6" fill="none" stroke="{p["steel"]}" stroke-width="2"/>'
            f'<rect x="-24" y="-24" width="48" height="12" rx="2" fill="{p["white"]}" stroke="{p["line"]}"/>'
            f'<rect x="-30" y="-29" width="60" height="5" fill="#1B2A52" stroke="{c["cyan"]}" stroke-width=".7"/>'
            f'<path d="M16 -29V-48" stroke="{p["steel"]}" stroke-width="2"/>'
            f'<rect x="10" y="-56" width="14" height="8" rx="1.5" fill="{p["white"]}" stroke="{p["line"]}"/>'
            f'<circle cx="21" cy="-52" r="1.8" fill="{c["cyan"]}"/>'
            f'<path d="M-20 -29l-8-14" stroke="{p["steel"]}" stroke-width="1.2"/>'
            f'{wheel(-24)}{wheel(0)}{wheel(24)}'
            f'<g class="dust" fill="{c["dim"]}"><circle cx="-34" cy="2" r="2"/><circle cx="-40" cy="-1" r="1.4"/>'
            f'<circle cx="-46" cy="1" r="1"/></g></g></g>')


def _station(c: dict, p: dict) -> str:
    panels = "".join(f'<rect x="{x}" y="-9" width="9" height="18" fill="#1B2A52" stroke="{c["cyan"]}" '
                     f'stroke-width=".6"/>' for x in (-30, -20, 11, 21))
    return (f'<g id="station"><g class="stn"><path d="M-30 0H30" stroke="{p["steel"]}" stroke-width="1.6"/>'
            f'{panels}<rect x="-8" y="-3.5" width="16" height="7" rx="2" fill="{p["white"]}" stroke="{p["line"]}"/>'
            f'<circle cx="0" cy="0" r="1.6" fill="{c["red"]}" class="blink b2"/></g></g>')


def _sats(c: dict) -> str:
    orbit = "M840 70a90 26 -12 1 0 180 0a90 26 -12 1 0 -180 0"
    sat = lambda i: (f'<g class="sat s{i}"><rect x="-3" y="-3" width="6" height="6" fill="{c["text"]}"/>'
                     f'<rect x="-13" y="-2" width="8" height="4" fill="{c["cyan"]}"/>'
                     f'<rect x="5" y="-2" width="8" height="4" fill="{c["cyan"]}"/></g>')
    return (f'<g id="sats"><path d="{orbit}" fill="none" stroke="{c["hairline"]}" stroke-dasharray="2 5"/>'
            f'{sat(0)}{sat(1)}{sat(2)}</g>')


def build(theme: str, data: dict) -> dict:
    c, p = THEMES[theme], _pal(theme)
    dark = theme == "dark"
    body = [
        f'<defs>{glow(theme, "gl", c["saffron"], 3)}{glow(theme, "gc", c["cyan"], 2)}'
        f'<radialGradient id="flame" cx="50%" cy="10%" r="90%"><stop offset="0" stop-color="#FFF6DC"/>'
        f'<stop offset=".35" stop-color="{c["saffron"]}"/><stop offset="1" stop-color="{c["red"]}" '
        f'stop-opacity="0"/></radialGradient>'
        f'<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["void"]}"/>'
        f'<stop offset=".8" stop-color="{"#0D1430" if dark else "#EFEBE1"}"/></linearGradient>'
        f'<radialGradient id="earth" cx="35%" cy="35%"><stop offset="0" stop-color="#6FD6FF"/>'
        f'<stop offset=".6" stop-color="#1F6FB2"/><stop offset="1" stop-color="#0B2A55"/></radialGradient>'
        f'<pattern id="foam" width="6" height="6" patternUnits="userSpaceOnUse"><rect width="6" height="6" '
        f'fill="{p["tank"]}"/><circle cx="1.5" cy="1.5" r=".8" fill="{p["tank2"]}" opacity=".55"/>'
        f'<circle cx="4.5" cy="4.2" r=".6" fill="#7A3A10" opacity=".35"/></pattern></defs>',
        f'<rect width="{W}" height="{H}" rx="18" fill="url(#sky)"/>',
        f'<g fill="{c["star"]}">{starfield(W, 340, 150, 42)}</g>',
        # ringed planet + Earth
        f'<g opacity="{".9" if dark else ".75"}"><circle cx="612" cy="58" r="13" fill="{c["violet"]}" '
        f'opacity=".8"/><ellipse cx="612" cy="58" rx="26" ry="6" fill="none" stroke="{c["violet"]}" '
        f'stroke-width="1.6" transform="rotate(-18 612 58)"/></g>',
        f'<circle cx="930" cy="70" r="30" fill="url(#earth)"/>'
        f'<path d="M914 58q8-6 14 2t-4 12q-8 2-10-6zM936 78q6-4 10 2l-4 8q-6 0-6-10z" fill="#5BBF7A" opacity=".8"/>',
        _sats(c), _station(c, p),
        # regolith ground
        f'<path d="M0 404H{W}V{H - 18}Q{W} {H} {W - 18} {H}H18Q0 {H} 0 {H - 18}z" fill="{p["rego"]}"/>',
        "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{rx * .28:.1f}" fill="none" stroke="{c["hairline"]}"/>'
                for x, y, rx in ((420, 448, 22), (560, 462, 12), (880, 452, 30), (60, 456, 16), (300, 470, 9))),
        f'<path d="M0 404H{W}" stroke="{c["hairline"]}"/>',
        _colony(c, p), _tower(c, p),
        # pad + flame trench
        f'<path d="M{CX - 70} {BASE - 12}h140l10 12h-160z" fill="{p["steel"]}"/>'
        f'<rect x="{CX - 22}" y="{BASE}" width="44" height="10" fill="{c["void"]}"/>',
        _stack(c, p, theme),
        "".join(f'<circle class="sm sm{i}" cx="{CX + (i - 5) * 13}" cy="{BASE + 2}" r="{8 + i % 3 * 4}"/>'
                for i in range(11)).join((f'<g fill="{"#9AA3B8" if dark else "#C9C4B8"}" opacity=".7">', '</g>')),
        _rover(c, p),
    ]
    pad, _ = dotfont.render("PAD 9¾", CX - 52, BASE + 26, 2.6, 1, "pad")
    body.append(f'<g fill="{c["saffron"]}" aria-label="PAD 9¾">{pad}</g>')
    # HUD + countdown
    body.append(f'<text x="40" y="44" font-family="{MONO}" font-size="14" fill="{c["dim"]}" letter-spacing="2">'
                f'MISSION VNK · 13.08°N 80.27°E · STATUS <tspan fill="{c["saffron"]}">GO</tspan></text>')
    for i, label in enumerate(("T-3", "T-2", "T-1", "T-0")):
        g_, _ = dotfont.render(label, 40, 64, 4, 1.6, f"cd c{3 - i}")
        body.append(f'<g fill="{c["saffron"]}" aria-label="{label}"{fx(theme, "gl")}>{g_}</g>')
    # name block
    name, pitch = data["name"].upper(), 5.4
    nw = dotfont.width(name, pitch)
    nx = 960 - nw
    ng, _ = dotfont.render(name, nx, 128, pitch, 2.1, "t-name")
    body.append(f'<g fill="{c["text"]}" aria-label="{esc(data["name"])}">{ng}</g>')
    body.append(f'<rect x="{nx}" y="182" width="{nw:.0f}" height="2" fill="{c["saffron"]}"/>')
    body.append(f'<clipPath id="typ"><rect class="typ" x="{nx}" y="196" width="{nw:.0f}" height="34"/></clipPath>')
    body.append(f'<text clip-path="url(#typ)" x="{nx}" y="220" font-family="{MONO}" font-size="20" '
                f'fill="{c["cyan"]}" letter-spacing="1">{esc(data["tagline"])}<tspan class="cur">▍</tspan></text>')
    body.append(f'<text x="{nx}" y="254" font-family="{MONO}" font-size="15" fill="{c["dim"]}">'
                f'{esc(data["education"]["degree"])} · {esc(data["education"]["class_of"])} · '
                f'{esc(data["location"])}</text>')
    # internship beacon chip
    chip = "OPEN FOR INTERNSHIPS · AI/ML · CV · ROBOTICS · SPACE"
    cw = len(chip) * 8.6 + 44
    body.append(f'<g id="beacon"><rect x="{nx}" y="272" width="{cw:.0f}" height="30" rx="15" '
                f'fill="{"#1A1208" if dark else "#FFF4E8"}" stroke="{c["saffron"]}"/>'
                f'<circle class="ping" cx="{nx + 18}" cy="287" r="5" fill="none" stroke="{c["saffron"]}"/>'
                f'<circle cx="{nx + 18}" cy="287" r="4" fill="{c["saffron"]}"{fx(theme, "gl")}/>'
                f'<text x="{nx + 32}" y="292" font-family="{MONO}" font-size="14" font-weight="700" '
                f'letter-spacing=".6" fill="{c["saffron"]}">{chip}</text></g>')

    css = (".cd{opacity:0}.c0{opacity:1}.st{opacity:.75}.flm,.sm{opacity:0}"
           ".sat{offset-path:path('M840 70a90 26 -12 1 0 180 0a90 26 -12 1 0 -180 0')}"
           ".s0{offset-distance:10%}.s1{offset-distance:43%}.s2{offset-distance:76%}"
           ".stn{offset-path:path('M420 112Q700 8 1060 40');offset-distance:30%;offset-rotate:auto}"
           ".dust{opacity:0}.arm{transform-box:view-box;transform-origin:" + f"{CX - 62}px {BASE - 196}px" + "}")
    motion = (
        ".st1{animation:tw 4s ease-in-out infinite}.st2{animation:tw 6s ease-in-out infinite 1s}"
        "@keyframes tw{50%{opacity:.15}}"
        ".sat{animation:orb 22s linear infinite}.s1{animation-delay:-7.3s}.s2{animation-delay:-14.6s}"
        "@keyframes orb{from{offset-distance:0%}to{offset-distance:100%}}"
        ".stn{animation:stn 30s linear infinite}@keyframes stn{0%{offset-distance:0%;opacity:0}"
        "8%,90%{opacity:1}100%{offset-distance:100%;opacity:0}}"
        ".blink{animation:bl 1.6s steps(1) infinite}.b2{animation-delay:.5s}.b3{animation-delay:1.1s}"
        ".beam{animation:bl 1.2s steps(1) infinite}@keyframes bl{50%{opacity:.15}}"
        ".dome{animation:dm 5s ease-in-out infinite}@keyframes dm{50%{fill-opacity:.24}}"
        ".ping{transform-box:fill-box;transform-origin:center;animation:pg 1.8s ease-out infinite}"
        "@keyframes pg{from{transform:scale(1);opacity:1}to{transform:scale(3.2);opacity:0}}"
        ".drv{animation:drv 30s linear infinite}@keyframes drv{0%{transform:translateX(-20px);opacity:0}"
        "4%{opacity:1}92%{opacity:1}100%{transform:translateX(250px);opacity:0}}"
        ".whl{animation:sp 1.4s linear infinite}@keyframes sp{to{transform:rotate(360deg)}}"
        ".dust{animation:du 1.4s ease-out infinite}@keyframes du{0%{opacity:.7;transform:translateX(0)}"
        "100%{opacity:0;transform:translateX(-10px) translateY(-4px)}}"
        f".c3{{animation:c3 {T}s infinite}}.c2{{animation:c2 {T}s infinite}}.c1{{animation:c1 {T}s infinite}}"
        f".c0{{animation:c0 {T}s infinite}}"
        "@keyframes c3{0%,5.9%{opacity:1}6%,100%{opacity:0}}"
        "@keyframes c2{0%,5.9%{opacity:0}6%,11.9%{opacity:1}12%,100%{opacity:0}}"
        "@keyframes c1{0%,11.9%{opacity:0}12%,17.9%{opacity:1}18%,100%{opacity:0}}"
        "@keyframes c0{0%,17.9%{opacity:0}18%,100%{opacity:1}}"
        f".arm{{animation:arm {T}s ease-in-out infinite}}"
        "@keyframes arm{0%,6%{transform:rotate(0)}14%,92%{transform:rotate(-78deg)}100%{transform:rotate(0)}}"
        f".rk{{animation:rk {T}s cubic-bezier(.5,0,.85,.35) infinite}}"
        "@keyframes rk{0%,21%{transform:translate(" + f"{CX}px,{BASE - 12}px" + ");opacity:1}"
        "50%{transform:translate(" + f"{CX + 40}px,{BASE - 700}px" + ");opacity:1}"
        "50.1%,94%{transform:translate(" + f"{CX}px,{BASE - 12}px" + ");opacity:0}100%{opacity:1}}"
        f".flm{{animation:flm {T}s infinite;transform-box:fill-box;transform-origin:50% 0}}"
        "@keyframes flm{0%,16%{opacity:0;transform:scaleY(.2)}20%{opacity:1;transform:scaleY(1)}"
        "30%{transform:scaleY(1.5)}50%{opacity:1;transform:scaleY(1.8)}51%,100%{opacity:0}}"
        f".sm{{animation:sm {T}s ease-out infinite}}"
        + "".join(f".sm{i}{{animation-delay:{i * 0.07:.2f}s}}" for i in range(11))
        + "@keyframes sm{0%,18%{opacity:0;transform:translate(0,0) scale(.4)}"
        "24%{opacity:.95}58%{opacity:0;transform:translate(0,-34px) scale(2.8)}100%{opacity:0}}"
        f".t-name{{animation:nm {T}s infinite}}@keyframes nm{{0%,42%{{opacity:0;filter:blur(3px)}}"
        "58%,100%{opacity:1;filter:none}}"
        f".typ{{animation:typ {T}s steps(32) infinite}}@keyframes typ{{0%,58%{{width:0}}78%,100%{{width:"
        + f"{nw:.0f}px" + "}}"
        ".cur{animation:cur 1s steps(1) infinite}@keyframes cur{50%{opacity:0}}"
    )
    title = (f'{data["name"]}: {data["tagline"]}. Open for internships. An orbiter stack lifts off from launch '
             f'pad 9¾ beside a dome colony, a rover, a space station and satellites.')
    return {"hero/hero": frame(W, H, "".join(body), css, motion, title)}
