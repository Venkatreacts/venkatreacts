"""The black notebook (v2): hand-built blackletter title, a self-writing line, the rules, an original suited figure
with a red tie and raised pen under a rim light, drifting feathers and pages, and an apple rolling past."""
from svgkit import MONO, SERIF, THEMES, esc, frame

W, H = 1000, 520
LINE = "cardio_risk_model.fit()  — cause of success: held-out validation"
NUMERALS = ["I", "II", "III", "IV", "V", "VI"]
XH, SW = 34, 7  # blackletter x-height and stem width


def apple_shape(cls: str = "") -> str:
    """48x48 apple centred on (0,0)."""
    return (f'<g class="{cls}"><path fill="#D7262E" d="M0 -10C-6 -16 -18 -14 -19 -2C-20 10 -11 20 -4 19'
            f'C-2 18 2 18 4 19C11 20 20 10 19 -2C18 -14 6 -16 0 -10Z"/>'
            f'<path fill="#FF7A7A" opacity=".55" d="M-12 -6C-14 -2 -13 4 -10 8C-12 2 -11 -2 -8 -6Z"/>'
            f'<path stroke="#5A3A1E" stroke-width="2.5" stroke-linecap="round" d="M0 -10C0 -15 2 -19 4 -21"/>'
            f'<path fill="#3CB371" d="M3 -17C8 -22 14 -21 16 -18C11 -14 6 -14 3 -17Z"/></g>')


# ---- hand-built textura (no font files): stems with lozenge ends, hairline and thick joins -------------
def _stem(x, top, bot):
    return f"M{x} {top + 4}L{x + SW / 2} {top}L{x + SW} {top + 4}V{bot - 4}L{x + SW / 2} {bot}L{x} {bot - 4}Z"


def _quad(x1, y1, x2, y2, t=4):
    return f"M{x1} {y1}L{x2} {y2}L{x2} {y2 + t}L{x1} {y1 + t}Z"


def _glyph(ch, x, base):
    top, g = base - XH, []
    if ch == "n":
        g += [_stem(x, top + 2, base), _stem(x + 15, top + 2, base), _quad(x + SW, top + 4, x + 15, top)]
        return g, 24
    if ch == "h":
        g += [_stem(x, top - 18, base), _stem(x + 15, top + 2, base + 6), _quad(x + SW, top + 4, x + 15, top)]
        return g, 24
    if ch == "o":
        g += [_stem(x, top + 2, base - 2), _stem(x + 15, top + 2, base - 2), _quad(x + 3, top + 2, x + 18, top - 1),
              _quad(x + 3, base - 3, x + 18, base - 6)]
        return g, 24
    if ch == "e":
        g += [_stem(x, top + 2, base - 2), _stem(x + 14, top + 2, top + 16), _quad(x + 3, top + 2, x + 17, top - 1),
              _quad(x + SW, top + 15, x + 16, top + 13, 3), _quad(x + 3, base - 3, x + 18, base - 8, 3)]
        return g, 23
    if ch == "t":
        g += [_stem(x, top - 10, base - 2), f"M{x - 4} {top + 2}h{SW + 10}v4h-{SW + 10}Z",
              _quad(x + 3, base - 3, x + 13, base - 7, 3)]
        return g, 18
    if ch == "b":
        g += [_stem(x, top - 18, base - 2), _stem(x + 15, top + 2, base - 2), _quad(x + SW, top + 4, x + 18, top - 1),
              _quad(x + 3, base - 3, x + 18, base - 6)]
        return g, 24
    if ch == "k":
        g += [_stem(x, top - 18, base), _quad(x + SW, top + 18, x + 17, top + 4, 4),
              f"M{x + 15} {top}l5 4-3 5-5-4z", _quad(x + SW, top + 16, x + 18, base - 3, 5)]
        return g, 24
    return g, 14  # space


def gothic(word: str, x: float, base: float, cls: str, fill: str) -> str:
    paths = []
    for ch in word:
        g, adv = _glyph(ch, x, base)
        paths += g
        x += adv
    return f'<path id="gothic" class="{cls}" fill="{fill}" d="{"".join(paths)}"/>'


def _figure() -> str:
    """Original three-quarter figure: swept hair, suit, white collar, red tie, raised hand with a pen."""
    jacket, rim, skin, hair = "#17171D", "#E5484D", "#2A211E", "#0C0C0F"
    return (
        f'<g id="figure" transform="translate(820 520)">'
        f'<path d="M-150 0C-146 -96 -116 -156 -56 -176L0 -152L56 -178C116 -156 146 -96 150 0Z" fill="{jacket}"/>'
        f'<path d="M150 0C146 -96 116 -156 56 -178" fill="none" stroke="{rim}" stroke-width="3" opacity=".9"/>'
        f'<path d="M-56 -176L-8 -96L-30 -60M56 -178L8 -96L30 -60" fill="none" stroke="#2C2C36" stroke-width="3"/>'
        f'<path d="M-24 -170L0 -100L24 -172L12 -178L0 -160L-12 -178Z" fill="#E9E6DF"/>'
        f'<path d="M-7 -160H7L10 -150L5 -104L0 -94L-5 -104L-10 -150Z" fill="#C8102E"/>'
        f'<path d="M-7 -160H7L5 -151H-5Z" fill="#8E0B20"/>'
        f'<rect x="-15" y="-206" width="30" height="34" fill="{skin}"/>'
        f'<path d="M-30 -250C-34 -296 26 -306 38 -262C42 -236 34 -214 18 -204C6 -198 -12 -200 -22 -210'
        f'C-30 -220 -30 -236 -30 -250Z" fill="{skin}"/>'
        f'<path d="M38 -262C42 -236 34 -214 18 -204" fill="none" stroke="{rim}" stroke-width="2.5"/>'
        f'<path d="M-40 -246C-46 -300 10 -318 42 -278C48 -266 46 -252 40 -240L34 -258L26 -236L20 -258L10 -232'
        f'L4 -256L-8 -234L-12 -256L-24 -238L-28 -256L-38 -234Z" fill="{hair}"/>'
        f'<path d="M42 -278C48 -266 46 -252 40 -240" fill="none" stroke="{rim}" stroke-width="2" opacity=".7"/>'
        f'<path d="M-128 -60C-134 -130 -118 -200 -86 -262L-54 -250C-74 -196 -86 -138 -84 -66Z" fill="{jacket}"/>'
        f'<path d="M-90 -272C-100 -280 -96 -296 -84 -300L-58 -292C-48 -286 -50 -268 -56 -258L-82 -254Z" '
        f'fill="{skin}"/><path d="M-96 -262L-56 -250" stroke="#E9E6DF" stroke-width="5"/>'
        f'<g class="pen"><path d="M-104 -318L-62 -262" stroke="#0F0F12" stroke-width="5" stroke-linecap="round"/>'
        f'<path d="M-104 -318L-62 -262" stroke="#C9A23A" stroke-width="1.2"/>'
        f'<circle cx="-60" cy="-259" r="2.4" fill="{rim}"/></g></g>')


def _feather(i: int, x: float) -> str:
    return (f'<g class="fx f{i}" transform="translate({x} -30)"><g class="sw"><path d="M0 -16C7 -10 8 6 0 18'
            f'C-7 6 -7 -10 0 -16Z" fill="#1E1E24" stroke="#3A3A44"/><path d="M0 -14V22" stroke="#4A4A55"/></g></g>')


def build(theme: str, data: dict) -> dict:
    c = THEMES[theme]
    page, ink = "#0A0A0C", "#EDEDED"
    lw = len(LINE) * 9.6
    body = [
        f'<defs><clipPath id="pg"><rect width="{W}" height="{H}" rx="14"/></clipPath>'
        f'<radialGradient id="spot" cx="82%" cy="40%" r="45%"><stop offset="0" stop-color="#3A1418" '
        f'stop-opacity=".9"/><stop offset="1" stop-color="#0A0A0C" stop-opacity="0"/></radialGradient></defs>',
        f'<rect width="{W}" height="{H}" rx="14" fill="{page}" stroke="{c["hairline"]}"/>',
        f'<g clip-path="url(#pg)"><rect width="{W}" height="{H}" fill="url(#spot)"/>',
        "".join(f'<path d="M24 {y}H660" stroke="#1C1C22"/>' for y in range(150, H - 40, 34)),
        f'<path d="M80 18V{H - 18}" stroke="#4A1418"/>',
        gothic("the notebook", 100, 92, "ttl", ink),
        f'<path d="M100 108H420" stroke="{c["red"]}" stroke-width="2"/>',
        f'<text x="100" y="134" font-family="{SERIF}" font-size="15" letter-spacing="6" fill="#9A9AA2">'
        f'RULES OF THE NOTEBOOK</text>',
        f'<text x="640" y="40" text-anchor="end" font-family="{MONO}" font-size="14" fill="{c["red"]}">'
        f'HOW TO USE IT · v2</text>',
        f'<clipPath id="wr"><rect class="wr" x="100" y="150" width="{lw:.0f}" height="40"/></clipPath>',
        f'<text clip-path="url(#wr)" x="100" y="178" font-family="{SERIF}" font-size="19" font-style="italic" '
        f'fill="{ink}">{esc(LINE)}</text>',
        f'<circle class="nib" cx="100" cy="176" r="3" fill="{c["red"]}"/>',
        _figure(),
        "".join(_feather(i, x) for i, x in enumerate((560, 700, 890, 960, 640))),
        "".join(f'<rect class="fx f{i + 5}" x="{x}" y="-40" width="18" height="24" rx="1" fill="#E9E6DF" '
                f'opacity=".8" transform="rotate({r} {x} -40)"/>' for i, (x, r) in enumerate(((760, 14), (930, -20)))),
    ]
    for i, rule in enumerate(data["rules"]):
        body.append(f'<text class="rule" x="100" y="{232 + i * 34}" font-family="{SERIF}" font-size="17" '
                    f'fill="#C9C9CF"><tspan fill="{c["red"]}" font-weight="700">{NUMERALS[i]}.</tspan> '
                    f'{esc(rule)}</text>')
    body.append(f'<g transform="translate(0 {H - 30})"><g class="roll"><g class="spin">'
                f'{apple_shape("apple")}</g></g></g></g>')
    motion = (".wr{animation:wr 9s steps(60) infinite}"
              "@keyframes wr{0%{width:0}55%,100%{width:%spx}}".replace("%s", f"{lw:.0f}")
              + ".nib{animation:nib 9s steps(60) infinite}"
              "@keyframes nib{0%{transform:translateX(0);opacity:1}55%{transform:translateX(" + f"{lw:.0f}px"
              + ");opacity:1}56%,100%{opacity:0}}"
              ".roll{animation:roll 12s linear infinite}@keyframes roll{from{transform:translateX(-40px)}"
              f"to{{transform:translateX({W + 40}px)}}}}"
              ".spin{animation:spin 2s linear infinite}@keyframes spin{to{transform:rotate(360deg)}}"
              ".fx{animation:fall 14s linear infinite}"
              + "".join(f".f{i}{{animation-delay:-{i * 2.3:.1f}s}}" for i in range(7))
              + "@keyframes fall{from{translate:0 0}to{translate:-60px 600px}}"
              ".sw{animation:sw 3s ease-in-out infinite alternate}@keyframes sw{from{transform:rotate(-30deg)}"
              "to{transform:rotate(30deg)}}"
              ".pen{animation:pn 9s ease-in-out infinite}@keyframes pn{0%,50%{transform:none}55%{transform:"
              "translate(3px,4px)}60%,100%{transform:none}}"
              ".ttl{animation:tt 6s ease-in-out infinite}@keyframes tt{50%{opacity:.82}}")
    css = ".roll{transform:translateX(930px)}.fx{translate:0 240px}"
    title = ("A black notebook titled 'the notebook' in hand-drawn blackletter. A line writes itself: " + LINE
             + ". Rules: " + " ".join(data["rules"]) + " A suited figure with a red tie raises a pen while feathers "
             "and pages drift down and a red apple rolls past.")
    return {"eggs/notebook": frame(W, H, "".join(body), css, motion, title)}


def apple(theme: str, data: dict) -> dict:
    return {"eggs/apple": frame(48, 48, f'<g transform="translate(24 26)">{apple_shape()}</g>', "", "",
                                "red apple")}
