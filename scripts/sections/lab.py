"""Venky's Lab: an original pixel-art room (200x112 grid, 5 px per pixel).

Night window + telescope, desk with code and telemetry monitors, Venky from behind in a plaid shirt, upright piano
with floating notes, easel, shelf with rocket / satellite / hypercar models, Jesko poster, chess table, string lights.
"""
import math

import dotfont
from svgkit import MONO, THEMES, esc, frame

GW, GH, S = 200, 112, 5
W, H = GW * S, GH * S


def _pal(theme: str) -> dict:
    d = theme == "dark"
    return dict(
        wall="#141B33" if d else "#E6DCC8", wall2="#10162B" if d else "#D9CCB4", trim="#2A2440" if d else "#9C7F5C",
        floor="#2B1F1A" if d else "#B88A5A", floor2="#231915" if d else "#A47A4E", rug="#3B1E2E" if d else "#8E3B46",
        rug2="#5A2A40" if d else "#B4555E", sky="#070B1C", frame="#3A3150" if d else "#7A5C3E",
        curtain="#4A2340" if d else "#9A4A5A", curtain2="#3A1A32" if d else "#7E3A4A", moon="#F3E9C6",
        wood="#6B4228" if d else "#8A5A36", wood2="#4E2F1C" if d else "#6A4228", bezel="#1E2233", screen="#071022",
        skin="#8A5A3C", hair="#121212", plaid="#8E2A2A", plaid2="#C45A3A", plaid3="#2A1C1C", chair="#22262F",
        pw="#3A2216", pw2="#2A170E", ivory="#EDE6D3", black="#0B0B0E", paper="#F2EEE2", white="#E9EDF4",
        red="#D23B3B", green="#4CAF50", gold="#C9A23A", cyan="#4FD1C5", violet="#8B7CF6", saffron="#FF8A1F",
        steel="#6A7591", glass="#1A2B4A", canvas="#F4F0E6", parch="#E6D3A3", parch2="#B89A62", neon="#FF5FA2")


class Px:
    """Collects grid rects per object and per colour so the output stays small."""

    def __init__(self):
        self.objs = []

    def obj(self, oid: str = "", cls: str = "", extra: str = ""):
        self.objs.append([oid, cls, extra, {}])
        return self

    def r(self, x, y, w, h, col):
        self.objs[-1][3].setdefault(col, []).append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}"/>')
        return self

    def raw(self, s: str):
        self.objs[-1][3].setdefault("", []).append(s)
        return self

    def line(self, x0, y0, x1, y1, col):
        dx, dy = abs(x1 - x0), -abs(y1 - y0)
        sx, sy = (1 if x0 < x1 else -1), (1 if y0 < y1 else -1)
        err = dx + dy
        while True:
            self.r(x0, y0, 1, 1, col)
            if (x0, y0) == (x1, y1):
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy
                x0 += sx
            if e2 <= dx:
                err += dx
                y0 += sy
        return self

    def svg(self) -> str:
        out = []
        for oid, cls, extra, cols in self.objs:
            inner = "".join((f'<g fill="{c}">{"".join(rs)}</g>' if c else "".join(rs)) for c, rs in cols.items())
            a = (f' id="{oid}"' if oid else "") + (f' class="{cls}"' if cls else "") + extra
            out.append(f"<g{a}>{inner}</g>")
        return "".join(out)


def _room(px, k):
    px.obj("room").r(0, 0, GW, 80, k["wall"]).r(0, 68, GW, 11, k["wall2"]).r(0, 0, GW, 3, k["trim"])
    px.r(0, 79, GW, 1, k["trim"]).r(0, 80, GW, 32, k["floor"])
    for y in (86, 93, 101, 108):
        px.r(0, y, GW, 1, k["floor2"])
    for i, y in enumerate((80, 87, 94, 102)):
        for x in range(7 + i * 11 % 23, GW, 31):
            px.r(x, y, 1, 6 if y < 102 else 6, k["floor2"])
    px.r(40, 92, 74, 13, k["rug"]).r(40, 92, 74, 1, k["rug2"]).r(40, 104, 74, 1, k["rug2"])
    for x in range(43, 112, 6):
        px.r(x, 97, 3, 3, k["rug2"])


def _window(px, k):
    px.obj("window").r(6, 7, 62, 1, k["trim"]).r(14, 10, 46, 40, k["frame"]).r(16, 12, 42, 36, k["sky"])
    for x, y in ((19, 15), (27, 20), (33, 14), (22, 27), (44, 33), (54, 26), (40, 18), (30, 38), (51, 41)):
        px.r(x, y, 1, 1, "#C9D2F0")
    px.r(49, 15, 4, 1, k["moon"]).r(48, 16, 6, 3, k["moon"]).r(49, 19, 4, 1, k["moon"]).r(51, 17, 1, 1, "#D8CCA0")
    # far horizon: launch tower silhouette
    px.r(16, 44, 42, 4, "#0C1530").r(24, 36, 2, 8, "#1A2448").r(27, 39, 1, 5, "#1A2448")
    px.r(36, 12, 2, 36, k["frame"]).r(16, 29, 42, 2, k["frame"]).r(12, 50, 50, 2, k["trim"])
    px.obj(cls="tw").r(19, 15, 1, 1, "#FFFFFF").r(44, 33, 1, 1, "#FFFFFF").r(54, 26, 1, 1, "#FFFFFF")
    px.obj(extra=' clip-path="url(#win)"').raw(
        f'<g class="streak"><rect x="20" y="40" width="1" height="2" fill="{k["white"]}"/>'
        f'<rect x="20" y="42" width="1" height="1" fill="{k["saffron"]}"/>'
        f'<rect x="19" y="43" width="1" height="2" fill="{k["saffron"]}" opacity=".6"/></g>')
    px.obj("curtains")
    for x0 in (8, 60):
        px.r(x0, 8, 6, 46, k["curtain"]).r(x0 + 2, 8, 1, 46, k["curtain2"]).r(x0 + 4, 10, 1, 44, k["curtain2"])


def _telescope(px, k):
    px.obj("telescope")
    for x1 in (36, 44, 52):
        px.line(44, 65, x1, 79, k["steel"])
    for i in range(7):  # tube as a pixel staircase aimed at the window
        px.r(43 - 2 * i, 60 - i, 3, 3, k["white"])
    px.r(42, 59, 1, 4, k["saffron"])  # band
    for i in range(5):
        px.r(41 - 2 * i, 57 - i, 2, 1, k["steel"])  # finder scope
    px.r(29, 53, 2, 4, k["black"]).r(46, 61, 2, 2, k["black"]).r(42, 63, 5, 3, k["steel"])
    px.obj(cls="led").r(45, 64, 1, 1, k["red"])


def _wall_art(px, k):
    # Jesko poster (original side-profile pixel art, no badge)
    px.obj("jesko").r(66, 8, 30, 22, k["frame"]).r(67, 9, 28, 20, "#0D1020")
    for y, c in ((9, "#1B1440"), (13, "#2A1650"), (17, "#3A1A4A")):
        px.r(67, y, 28, 4, c)
    px.r(67, 25, 28, 4, "#15121E")
    px.r(70, 21, 22, 2, k["saffron"]).r(69, 23, 25, 2, "#C4600F").r(75, 18, 10, 3, k["saffron"])
    px.r(77, 18, 6, 2, "#22305A").r(88, 16, 5, 1, k["black"]).r(90, 17, 1, 4, k["black"])
    px.r(71, 24, 4, 4, k["black"]).r(86, 24, 4, 4, k["black"]).r(72, 25, 2, 2, "#9AA3B8").r(87, 25, 2, 2, "#9AA3B8")
    px.r(93, 22, 1, 1, "#FFF2C0").r(68, 20, 2, 1, "#5A4A8A").r(68, 23, 1, 1, "#5A4A8A")
    # pinned star map + patches
    px.obj("map").r(100, 10, 22, 16, k["parch"]).r(100, 25, 22, 1, k["parch2"]).r(110, 9, 2, 2, k["red"])
    for x, y in ((103, 22), (106, 20), (109, 19), (112, 16), (115, 14), (118, 13)):
        px.r(x, y, 1, 1, "#6A4A2A")
    px.r(118, 12, 2, 2, k["red"])
    px.obj("patches")
    for x, c in ((126, k["cyan"]), (133, k["saffron"])):
        px.r(x + 1, 12, 4, 1, c).r(x, 13, 6, 4, c).r(x + 1, 17, 4, 1, c).r(x + 2, 14, 2, 2, k["wall"])
    # neon sign
    g = []
    x0 = 103
    for ch in "LAB":
        for ry, row in enumerate(dotfont.GLYPHS[ch]):
            for rx, bit in enumerate(row):
                if bit == "1":
                    g.append(f'<rect x="{x0 + rx}" y="{29 + ry}" width="1" height="1"/>')
        x0 += 6
    px.obj("neon", "neon").raw(f'<g fill="{k["neon"]}">{"".join(g)}</g>')


def _desk(px, k):
    px.obj("desk").r(66, 58, 70, 3, k["wood"]).r(66, 61, 70, 1, k["wood2"]).r(68, 62, 3, 18, k["wood2"])
    px.r(131, 62, 3, 18, k["wood2"]).r(115, 62, 16, 12, k["wood"]).r(122, 67, 3, 1, k["gold"])
    # lamp
    px.r(66, 57, 6, 1, k["steel"]).r(68, 45, 1, 12, k["steel"]).r(66, 42, 6, 3, k["saffron"])
    for mx in (72, 100):  # monitors
        px.r(mx, 36, 26, 17, k["bezel"]).r(mx + 1, 37, 24, 15, k["screen"]).r(mx + 12, 53, 3, 4, k["bezel"])
        px.r(mx + 8, 57, 11, 1, k["bezel"])
    px.r(80, 56, 22, 2, "#2B3040").r(106, 56, 3, 2, "#2B3040")
    for x in range(81, 101, 2):
        px.r(x, 56, 1, 1, "#4A5068")
    px.r(123, 53, 4, 5, k["white"]).r(127, 54, 1, 2, k["white"]).r(124, 54, 2, 1, "#5A3A22")
    # code (scrolls) + telemetry (scan bar)
    cols = (k["cyan"], k["violet"], k["saffron"], "#7FD48A", "#C9D2F0")
    lines = []
    for i in range(16):  # period 8, scrolled by 16 rows => seamless loop
        j = i % 8
        ind, w1 = (0, 2, 4, 2, 4, 6, 2, 0)[j], (6, 9, 5, 12, 7, 4, 10, 8)[j]
        lines.append(f'<rect x="{74 + ind}" y="{38 + i * 2}" width="{w1}" height="1" fill="{cols[j % 5]}"/>'
                     f'<rect x="{75 + ind + w1}" y="{38 + i * 2}" width="{(j * 7) % 6 + 2}" height="1" '
                     f'fill="#C9D2F0" opacity=".6"/>')
    px.obj(extra=' clip-path="url(#scrA)"').raw(f'<g class="code">{"".join(lines)}</g>')
    tel = "".join(f'<rect x="{101 + i}" y="{44 + round(4 * math.sin(i / 2.2))}" width="1" height="1" '
                  f'fill="{k["saffron"]}"/>' for i in range(23))
    px.obj(extra=' clip-path="url(#scrB)"').raw(
        f'<rect x="101" y="49" width="23" height="1" fill="#22305A"/><rect x="101" y="39" width="1" height="11" '
        f'fill="#22305A"/>{tel}<rect x="103" y="38" width="5" height="1" fill="{k["cyan"]}"/>'
        f'<rect class="scan" x="102" y="38" width="1" height="13" fill="{k["cyan"]}" opacity=".5"/>')
    px.obj(cls="steam").r(124, 50, 1, 2, "#B8C0D8").r(125, 48, 1, 2, "#B8C0D8").r(124, 46, 1, 1, "#B8C0D8")
    px.obj("notebook").r(110, 55, 9, 3, k["black"]).r(110, 55, 9, 1, "#26262C").r(117, 55, 1, 4, k["red"])
    px.obj("apple").r(119, 55, 3, 3, k["red"]).r(120, 54, 1, 1, "#4A2A12").r(121, 53, 1, 1, k["green"])


def _me(px, k):
    """Venky from behind: black hair, plaid shirt, typing at the desk, office chair."""
    px.obj("me").r(87, 66, 16, 4, k["chair"]).r(85, 70, 20, 3, k["chair"]).r(94, 73, 2, 5, k["chair"])
    px.r(88, 78, 14, 1, k["chair"]).r(87, 79, 2, 1, k["black"]).r(101, 79, 2, 1, k["black"])
    px.r(93, 50, 4, 2, k["skin"]).r(90, 43, 10, 8, k["hair"]).r(91, 42, 8, 1, k["hair"])
    px.r(89, 46, 1, 3, k["skin"]).r(100, 46, 1, 3, k["skin"])
    px.r(87, 52, 16, 15, k["plaid"])
    for x in range(88, 103, 3):
        px.r(x, 52, 1, 15, k["plaid3"])
    for y in range(54, 67, 3):
        px.r(87, y, 16, 1, k["plaid2"])
    px.r(84, 53, 3, 6, k["plaid"]).r(103, 53, 3, 6, k["plaid"]).r(84, 59, 3, 1, k["skin"])
    px.r(103, 59, 3, 1, k["skin"]).r(86, 52, 1, 2, k["plaid2"]).r(103, 52, 1, 2, k["plaid2"])


def _easel(px, k):
    px.obj("easel")
    px.line(147, 44, 140, 79, k["wood"]).line(147, 44, 154, 79, k["wood"]).line(147, 44, 147, 79, k["wood2"])
    px.r(139, 46, 17, 14, k["canvas"]).r(138, 60, 19, 1, k["wood"])
    px.r(141, 70, 7, 4, k["wood"]).r(142, 71, 1, 1, k["red"]).r(144, 71, 1, 1, k["cyan"]).r(146, 72, 1, 1, "#F2C94C")
    px.r(151, 74, 4, 6, "#5A6A8A").r(151, 70, 1, 4, k["wood"]).r(153, 69, 1, 5, k["wood"]).r(151, 69, 1, 1, k["red"])
    px.r(153, 68, 1, 1, k["cyan"])
    paint = (f'<rect x="141" y="48" width="13" height="10" fill="#1B2550"/><rect x="145" y="50" width="5" height="5" '
             f'fill="{k["saffron"]}"/><rect x="144" y="52" width="7" height="1" fill="{k["violet"]}"/>'
             f'<rect x="146" y="49" width="3" height="1" fill="#FFD08A"/><rect x="142" y="49" width="1" height="1" '
             f'fill="#fff"/><rect x="152" y="56" width="1" height="1" fill="#fff"/>')
    px.obj(extra=' clip-path="url(#paint)"').raw(paint)
    px.obj(cls="brush").r(0, 0, 1, 4, k["wood"]).r(0, 4, 1, 1, k["saffron"])


def _piano(px, k):
    px.obj("piano").r(156, 42, 42, 3, k["pw2"]).r(158, 45, 38, 35, k["pw"]).r(164, 52, 26, 2, k["pw2"])
    px.r(170, 45, 12, 7, k["paper"])
    for y in (47, 49):
        px.r(171, y, 10, 1, "#9A8F7A")
    px.r(173, 46, 1, 2, k["black"]).r(177, 48, 1, 2, k["black"])
    px.r(157, 59, 40, 2, k["pw2"]).r(158, 61, 38, 3, k["ivory"])
    for x in range(159, 195, 2):
        px.r(x, 61, 1, 3, "#BDB6A2")
    for i, x in enumerate(range(159, 195, 2)):
        if i % 7 not in (2, 6):
            px.r(x + 1, 61, 1, 2, k["black"])
    px.r(160, 66, 34, 12, k["pw2"]).r(162, 68, 30, 8, k["pw"]).r(172, 78, 2, 1, k["gold"]).r(176, 78, 2, 1, k["gold"])
    px.r(166, 71, 22, 2, k["pw2"]).r(167, 73, 2, 7, k["pw2"]).r(185, 73, 2, 7, k["pw2"])
    px.obj(cls="metro").r(189, 41, 1, 1, k["gold"]).r(188, 36, 3, 5, k["pw2"]).r(189, 35, 1, 6, k["gold"])
    notes = []
    for i, (x, y) in enumerate(((168, 40), (176, 38), (184, 41))):
        notes.append(f'<g class="note n{i}"><rect x="{x}" y="{y}" width="2" height="2" fill="{k["cyan"]}"/>'
                     f'<rect x="{x + 1}" y="{y - 4}" width="1" height="4" fill="{k["cyan"]}"/>'
                     f'<rect x="{x + 2}" y="{y - 4}" width="1" height="1" fill="{k["cyan"]}"/></g>')
    px.obj("notes").raw("".join(notes))


def _shelf(px, k):
    px.obj("shelf").r(142, 30, 56, 2, k["wood"]).r(144, 32, 2, 3, k["wood2"]).r(194, 32, 2, 3, k["wood2"])
    px.r(147, 19, 2, 11, k["white"]).r(147, 18, 2, 1, k["red"]).r(146, 27, 1, 3, k["red"]).r(149, 27, 1, 3, k["red"])
    px.r(147, 23, 2, 1, k["saffron"])
    px.r(157, 24, 3, 4, k["gold"]).r(153, 25, 4, 2, k["cyan"]).r(160, 25, 4, 2, k["cyan"]).r(157, 22, 2, 2, k["white"])
    px.r(158, 28, 1, 2, k["steel"])
    # hypercar model (low wedge, rear wing)
    px.r(167, 27, 16, 2, k["saffron"]).r(166, 28, 18, 1, "#C4600F").r(171, 25, 7, 2, k["glass"])
    px.r(181, 24, 3, 1, k["black"]).r(182, 25, 1, 2, k["black"]).r(168, 29, 3, 1, k["black"])
    px.r(178, 29, 3, 1, k["black"]).r(183, 27, 1, 1, "#FFF2C0")
    # origami crane
    px.r(189, 26, 5, 1, k["paper"]).r(190, 25, 3, 1, k["paper"]).r(191, 22, 1, 3, k["paper"])
    px.r(192, 21, 1, 1, k["paper"]).r(188, 27, 7, 1, "#CFC8B6").r(194, 26, 1, 1, k["red"])


def _chess(px, k):
    px.obj("chess").r(6, 70, 22, 2, k["wood"]).r(16, 72, 2, 7, k["wood2"]).r(11, 79, 12, 1, k["wood2"])
    for i in range(8):
        px.r(9 + i * 2, 68, 2, 2, "#E8DCC0" if i % 2 else "#3A2A20")
    px.r(11, 64, 2, 4, k["ivory"]).r(11, 63, 2, 1, k["ivory"]).r(12, 62, 1, 1, k["ivory"])
    px.r(15, 66, 2, 2, k["ivory"]).r(21, 64, 2, 4, k["black"]).r(21, 62, 2, 2, k["black"]).r(22, 61, 1, 1, k["gold"])
    px.r(25, 66, 1, 2, k["black"])


def _cat(px, k):
    fur = "#2E2E36"
    px.obj("cat").r(62, 98, 12, 4, fur).r(61, 99, 1, 3, fur).r(72, 95, 5, 4, fur).r(72, 94, 1, 1, fur)
    px.r(76, 94, 1, 1, fur).r(73, 97, 1, 1, "#F2C94C").r(75, 97, 1, 1, "#F2C94C").r(63, 102, 2, 1, fur)
    px.r(70, 102, 2, 1, fur)
    px.obj(cls="tail").r(56, 101, 6, 1, fur).r(55, 100, 1, 1, fur)


def _lights(px, k):
    cols = (k["red"], k["saffron"], k["cyan"], k["violet"], k["green"])
    px.obj("lights").raw(f'<path d="M0 4Q25 9 50 4T100 4T150 4T200 4" fill="none" stroke="#2A2A33" '
                         f'stroke-width=".5"/>')
    for i, x in enumerate(range(6, 200, 10)):
        t = (x % 50) / 50
        y = 4 + 5 * 4 * t * (1 - t) * (1 if (x // 50) % 2 == 0 else -1) * .9
        px.raw(f'<rect class="bulb u{i % 4}" x="{x}" y="{y:.1f}" width="2" height="2" fill="{cols[i % 5]}"/>')


def build(theme: str, data: dict) -> dict:
    k, c = _pal(theme), THEMES[theme]
    px = Px()
    for f in (_room, _window, _wall_art, _shelf, _telescope, _desk, _easel, _piano, _me, _chess, _cat, _lights):
        f(px, k)
    defs = ('<defs><clipPath id="win"><rect x="16" y="12" width="42" height="36"/></clipPath>'
            '<clipPath id="scrA"><rect x="73" y="37" width="24" height="15"/></clipPath>'
            '<clipPath id="scrB"><rect x="101" y="37" width="24" height="15"/></clipPath>'
            '<clipPath id="paint"><rect class="rev" x="141" y="48" width="13" height="10"/></clipPath>'
            '<radialGradient id="glw"><stop offset="0" stop-color="#FFD9A0" stop-opacity=".35"/>'
            '<stop offset="1" stop-color="#FFD9A0" stop-opacity="0"/></radialGradient></defs>')
    ambient = ('<polygon points="16,48 58,48 96,100 30,104" fill="#9FB4FF" opacity=".06"/>'
               '<ellipse cx="69" cy="52" rx="16" ry="12" fill="url(#glw)"/>'
               if theme == "dark" else "")
    body = (f'<rect width="{W}" height="{H}" rx="18" fill="{k["wall"]}"/>'
            f'<g transform="scale({S})" shape-rendering="crispEdges">{defs}{px.svg()}{ambient}</g>'
            f'<rect x="0" y="0" width="{W}" height="{H}" rx="18" fill="none" stroke="{c["hairline"]}"/>'
            f'<rect x="16" y="{H - 40}" width="372" height="26" rx="6" fill="#000" opacity=".45"/>'
            f'<text x="28" y="{H - 22}" font-family="{MONO}" font-size="14" letter-spacing="1.5" fill="#F2EEE2">'
            f'VENKY\'S LAB · CHENNAI · 23:59 IST · <tspan fill="{k["saffron"]}">LIVE</tspan></text>')
    css = ".brush{transform:translate(153px,44px)}"
    motion = (
        ".code{animation:cd 7s linear infinite}@keyframes cd{to{transform:translateY(-16px)}}"
        ".scan{animation:sc 3s linear infinite}@keyframes sc{from{transform:translateX(0)}to{transform:translateX(22px)}}"
        ".steam{animation:stm 2.4s ease-in-out infinite}@keyframes stm{0%{opacity:0;transform:translateY(2px)}"
        "50%{opacity:.8}100%{opacity:0;transform:translateY(-3px)}}"
        ".tw{animation:tw 3s steps(1) infinite}@keyframes tw{50%{opacity:0}}"
        ".streak{animation:stk 11s ease-in infinite}@keyframes stk{0%,60%{transform:translate(0,0);opacity:0}"
        "62%{opacity:1}100%{transform:translate(30px,-34px);opacity:1}}"
        ".led{animation:bl 1.3s steps(1) infinite}@keyframes bl{50%{opacity:.1}}"
        ".neon{animation:ne 5s steps(1) infinite}@keyframes ne{0%,100%{opacity:1}31%{opacity:.3}33%{opacity:1}"
        "35%{opacity:.4}37%{opacity:1}}"
        ".bulb{animation:bl 2s steps(1) infinite}.u1{animation-delay:.5s}.u2{animation-delay:1s}"
        ".u3{animation-delay:1.5s}"
        ".note{opacity:0;animation:nt 4.5s ease-out infinite}.n1{animation-delay:1.5s}.n2{animation-delay:3s}"
        "@keyframes nt{0%{opacity:0;transform:translateY(4px)}20%{opacity:1}100%{opacity:0;transform:translate(4px,-14px)}}"
        ".metro{transform-box:fill-box;transform-origin:50% 100%;animation:mt 1.2s ease-in-out infinite alternate}"
        "@keyframes mt{from{transform:rotate(-14deg)}to{transform:rotate(14deg)}}"
        ".tail{transform-box:fill-box;transform-origin:100% 50%;animation:tl 3s ease-in-out infinite}"
        "@keyframes tl{50%{transform:rotate(-12deg)}}"
        ".rev{animation:rv 9s ease-in-out infinite}@keyframes rv{0%{width:0}60%,100%{width:13px}}"
        ".brush{animation:br 9s ease-in-out infinite}@keyframes br{0%{transform:translate(141px,46px)}"
        "15%{transform:translate(146px,50px)}30%{transform:translate(144px,47px)}45%{transform:translate(150px,52px)}"
        "60%,100%{transform:translate(153px,44px)}}"
    )
    title = ("Venky's Lab, an original pixel-art room at night: a telescope at the window, a desk with code and "
             "telemetry on two monitors, Venky typing in a plaid shirt, an upright piano with floating notes, an "
             "easel mid-painting, a shelf with rocket, satellite and hypercar models, a Jesko poster, a chess table "
             "and blinking string lights.")
    return {"lab/lab": frame(W, H, body, css, motion, title)}
