"""Side quests v2: chess, piano, art & craft, hypercar garage (2x2 panels) and a language strip."""
import math

import dotfont
from svgkit import MONO, SANS, THEMES, esc, frame

W, H = 1000, 660
P = [(20, 16), (510, 16), (20, 282), (510, 282)]  # panel origins
PW, PH = 470, 250
CELL = 22
FILES = "abcdefgh"
START = {"e2": "♙", "d1": "♕", "e7": "♟", "b8": "♞", "e1": "♔", "e8": "♚", "f1": "♗", "g8": "♞"}
MOVES = [("e2", "e4"), ("e7", "e5"), ("d1", "h5"), ("b8", "c6")]
PHRASE = [0, 2, 4, 7, 9, 7, 4, 2]  # white-key indices played in order


def _panel(i, title, sub, c, panel):
    x, y = P[i]
    return (f'<rect x="{x}" y="{y}" width="{PW}" height="{PH}" rx="14" fill="{panel}" stroke="{c["hairline"]}"/>'
            f'<text x="{x + 18}" y="{y + 30}" font-family="{MONO}" font-size="14" font-weight="700" '
            f'letter-spacing="2" fill="{c["saffron"]}">{esc(title)}</text>'
            f'<text x="{x + PW - 18}" y="{y + 30}" text-anchor="end" font-family="{MONO}" font-size="14" '
            f'fill="{c["dim"]}">{esc(sub)}</text>')


def _chess(c, theme, elo):
    x0, y0 = P[0][0] + 22, P[0][1] + 46
    ls, ds = ("#2A3350", "#141A30") if theme == "dark" else ("#EFE8DA", "#C9BFA8")
    out = [f'<g id="chess">']
    for r in range(8):
        for f in range(8):
            out.append(f'<rect x="{x0 + f * CELL}" y="{y0 + r * CELL}" width="{CELL}" height="{CELL}" '
                       f'fill="{ls if (r + f) % 2 == 0 else ds}"/>')
    xy = lambda sq: (x0 + FILES.index(sq[0]) * CELL, y0 + (8 - int(sq[1])) * CELL)
    moving = {a: i for i, (a, _) in enumerate(MOVES)}
    for sq, pc in START.items():
        x, y = xy(sq)
        wht = pc in "♙♕♔♗"
        cls = f' class="mv m{moving[sq]}"' if sq in moving else ""
        out.append(f'<text{cls} x="{x + CELL / 2}" y="{y + CELL - 4}" text-anchor="middle" font-family="{SANS}" '
                   f'font-size="19" fill="{"#FFFFFF" if wht else "#111111"}" stroke="{"#111" if wht else "#fff"}" '
                   f'stroke-width=".6">{pc}</text>')
    g, _ = dotfont.render(str(elo), x0 + 210, y0 + 30, 7, 2.8, "elo")
    out.append(f'<g fill="{c["saffron"]}" aria-label="{elo}">{g}</g>')
    out.append(f'<text x="{x0 + 210}" y="{y0 + 110}" font-family="{MONO}" font-size="14" fill="{c["dim"]}">'
               f'RAPID ELO · {elo}</text><text x="{x0 + 210}" y="{y0 + 134}" font-family="{MONO}" font-size="14" '
               f'fill="{c["text"]}">1.e4 e5 2.Qh5 Nc6 …</text><text x="{x0 + 210}" y="{y0 + 166}" '
               f'font-family="{MONO}" font-size="14" fill="{c["cyan"]}">challenge me ↗</text></g>')
    motion = []
    for i, (a, b) in enumerate(MOVES):
        (x1, y1), (x2, y2) = xy(a), xy(b)
        s, e = 10 + i * 18, 18 + i * 18
        motion.append(f".m{i}{{animation:m{i} 9s ease-in-out infinite}}@keyframes m{i}{{0%,{s}%{{transform:none}}"
                      f"{e}%,92%{{transform:translate({x2 - x1}px,{y2 - y1}px)}}100%{{transform:none}}}}")
    return "".join(out), "".join(motion)


def _piano(c, theme):
    x0, y0 = P[1][0] + 24, P[1][1] + 108
    kw, n = 30, 14
    out = ['<g id="piano">']
    for k in range(n):
        out.append(f'<rect class="wk k{k}" x="{x0 + k * kw}" y="{y0}" width="{kw - 2}" height="116" rx="3" '
                   f'fill="#F4F1E8" stroke="#9A937E"/>')
    for k in range(n - 1):
        if k % 7 not in (2, 6):
            out.append(f'<rect x="{x0 + k * kw + 19}" y="{y0}" width="18" height="70" rx="2" fill="#141418"/>')
    for j, k in enumerate(PHRASE):
        out.append(f'<text class="nt q{j}" x="{x0 + k * kw + 8}" y="{y0 - 8}" font-family="{SANS}" font-size="20" '
                   f'fill="{c["cyan"]}">{"♪♫"[j % 2]}</text>')
    out.append(f'<path d="M{x0} {y0 - 50}h{n * kw - 2}" stroke="{c["hairline"]}"/>'
               f'<text x="{x0}" y="{y0 - 58}" font-family="{MONO}" font-size="14" fill="{c["dim"]}">'
               f'now playing · an original motif in C</text></g>')
    per = 0.5
    motion = (".wk{transition:none}"
              + "".join(f".k{k}{{animation:pr{j} 4s steps(1) infinite}}"
                        f"@keyframes pr{j}{{0%,{j * 12}%{{fill:#F4F1E8}}{j * 12 + .1}%,{j * 12 + 10}%{{fill:"
                        f"{c['saffron']}}}{j * 12 + 10.1}%,100%{{fill:#F4F1E8}}}}"
                        for j, k in enumerate(PHRASE) if k not in PHRASE[:j])
              + ".nt{opacity:0;animation:nt 4s ease-out infinite}"
              + "".join(f".q{j}{{animation-delay:{j * per:.1f}s}}" for j in range(len(PHRASE)))
              + "@keyframes nt{0%{opacity:0;transform:translateY(0)}6%{opacity:1}30%{opacity:0;"
              "transform:translateY(-40px)}100%{opacity:0}}")
    return "".join(out), motion


def _craft(c, theme):
    x0, y0 = P[2]
    paper = "#F4F0E6"
    out = ['<g id="craft">',
           f'<rect x="{x0 + 24}" y="{y0 + 50}" width="230" height="170" rx="4" fill="{paper}" stroke="#B8AE96"/>',
           f'<path class="stroke s1" d="M{x0 + 50} {y0 + 190}C{x0 + 90} {y0 + 120} {x0 + 170} {y0 + 110} '
           f'{x0 + 230} {y0 + 80}" fill="none" stroke="#1B2550" stroke-width="16" stroke-linecap="round"/>',
           f'<circle class="stroke s2" cx="{x0 + 150}" cy="{y0 + 130}" r="26" fill="none" '
           f'stroke="{c["saffron"]}" stroke-width="14"/>',
           f'<path class="stroke s3" d="M{x0 + 112} {y0 + 140}C{x0 + 140} {y0 + 120} {x0 + 170} {y0 + 118} '
           f'{x0 + 192} {y0 + 120}" fill="none" stroke="{c["violet"]}" stroke-width="5" stroke-linecap="round"/>',
           f'<g class="brush"><path d="M0 0L-30 -46" stroke="#8A5A36" stroke-width="6" stroke-linecap="round"/>'
           f'<path d="M0 0l-6 -8l8 -4z" fill="{c["saffron"]}"/></g>',
           # palette
           f'<path d="M{x0 + 290} {y0 + 200}C{x0 + 270} {y0 + 150} {x0 + 310} {y0 + 110} {x0 + 370} {y0 + 120}'
           f'C{x0 + 430} {y0 + 130} {x0 + 450} {y0 + 180} {x0 + 410} {y0 + 200}C{x0 + 390} {y0 + 210} '
           f'{x0 + 380} {y0 + 190} {x0 + 360} {y0 + 200}C{x0 + 340} {y0 + 214} {x0 + 300} {y0 + 222} '
           f'{x0 + 290} {y0 + 200}Z" fill="#C9A06A" stroke="#8A6A3A"/>'
           + "".join(f'<circle cx="{x0 + 300 + dx}" cy="{y0 + 150 + dy}" r="9" fill="{col}"/>'
                     for dx, dy, col in ((14, 4, c["red"]), (40, -10, c["saffron"]), (70, -8, "#F2C94C"),
                                         (96, 6, c["cyan"]), (110, 30, c["violet"])))
           + f'<circle cx="{x0 + 330}" cy="{y0 + 190}" r="8" fill="{"#0B1020" if theme == "dark" else "#FFFFFF"}"/>',
           # origami crane (folds)
           f'<g class="crane" transform="translate({x0 + 380} {y0 + 80})">'
           f'<path d="M-30 6L0 -4L30 6L0 12Z" fill="#E9E6DF" stroke="#9A937E"/>'
           f'<path class="wing" d="M0 -4L-10 -30L8 2Z" fill="#F6F3EC" stroke="#9A937E"/>'
           f'<path d="M30 6L40 -14L44 -12L36 8Z" fill="#E9E6DF" stroke="#9A937E"/>'
           f'<path d="M-30 6L-40 -10L-36 -10Z" fill="#E9E6DF" stroke="#9A937E"/></g></g>']
    motion = (".stroke{stroke-dasharray:400;animation:pt 8s ease-in-out infinite}"
              ".s2{animation-delay:.8s}.s3{animation-delay:1.6s}"
              "@keyframes pt{0%{stroke-dashoffset:400}40%,90%{stroke-dashoffset:0}100%{stroke-dashoffset:400}}"
              ".brush{offset-path:path('M" + f"{x0 + 50} {y0 + 190}C{x0 + 90} {y0 + 120} {x0 + 170} {y0 + 110} "
              f"{x0 + 230} {y0 + 80}" + "');animation:bp 8s ease-in-out infinite}"
              "@keyframes bp{0%{offset-distance:0%}40%,100%{offset-distance:100%}}"
              ".wing{transform-box:fill-box;transform-origin:50% 100%;animation:wg 2.2s ease-in-out infinite "
              "alternate}@keyframes wg{from{transform:scaleY(1)}to{transform:scaleY(-.6)}}")
    css = (".brush{offset-path:path('M" + f"{x0 + 50} {y0 + 190}C{x0 + 90} {y0 + 120} {x0 + 170} {y0 + 110} "
           f"{x0 + 230} {y0 + 80}" + "');offset-distance:100%;offset-rotate:0deg}")
    return "".join(out), motion, css


def _garage(c, theme):
    x0, y0 = P[3][0] + 40, P[3][1] + 190
    body = ("M12 -20L8 -42L30 -50C90 -56 120 -62 150 -80C175 -94 215 -96 240 -88C270 -78 300 -62 330 -52"
            "L372 -42C382 -38 384 -28 380 -20L332 -20A30 30 0 0 0 272 -20L112 -20A30 30 0 0 0 52 -20Z")
    wheel = lambda cx: (f'<g transform="translate({cx} -22)"><circle r="22" fill="#0B0B10" stroke="{c["text"]}" '
                        f'stroke-width="1.5"/><g class="spk">' + "".join(
                            f'<path d="M0 0L{14 * math.cos(a * 1.2566):.1f} '
                            f'{14 * math.sin(a * 1.2566):.1f}" stroke="{c["dim"]}" stroke-width="2"/>'
                            for a in range(5)) + f'</g><circle r="4" fill="{c["saffron"]}"/></g>')
    out = ['<g id="garage">',
           "".join(f'<path class="sl l{i}" d="M{x0 - 20 + i * 37 % 90} {y0 - 30 - i * 13 % 60}h{40 + i * 9 % 30}" '
                   f'stroke="{c["dim"]}" stroke-width="1.6" stroke-linecap="round"/>' for i in range(6)),
           f'<path class="road" d="M{x0 - 20} {y0 + 2}H{x0 + 400}" stroke="{c["hairline"]}" stroke-width="2" '
           f'stroke-dasharray="18 14"/>',
           f'<g class="car" transform="translate({x0} {y0})"><path d="{body}" fill="{c["saffron"]}" '
           f'fill-opacity=".14" stroke="{c["saffron"]}" stroke-width="2.4" stroke-linejoin="round"/>'
           f'<path d="M160 -76C180 -88 215 -89 238 -82L262 -70L170 -68Z" fill="{c["cyan"]}" fill-opacity=".18" '
           f'stroke="{c["text"]}" stroke-width="1.4"/>'
           f'<path d="M120 -46C140 -50 160 -48 176 -40L150 -26L112 -30Z" fill="#0B0B10" stroke="{c["text"]}" '
           f'stroke-width="1.2"/><path d="M40 -48L34 -74M58 -50L54 -74" stroke="{c["text"]}" stroke-width="2"/>'
           f'<path d="M14 -76L76 -78L74 -71L16 -69Z" fill="{c["text"]}"/>'
           f'<path d="M366 -40L378 -36" stroke="#FFF2C0" stroke-width="3" stroke-linecap="round"/>'
           f'<path d="M180 -60H290" stroke="{c["saffron"]}" stroke-width="1" opacity=".6"/>'
           f'{wheel(82)}{wheel(302)}</g>',
           f'<text x="{x0 - 22}" y="{y0 + 30}" font-family="{MONO}" font-size="14" fill="{c["dim"]}">'
           f'original line art · no badges</text></g>']
    motion = (".spk{animation:sp .6s linear infinite}@keyframes sp{to{transform:rotate(360deg)}}"
              ".road{animation:rd .8s linear infinite}@keyframes rd{to{stroke-dashoffset:32}}"
              ".sl{animation:sl 1.1s linear infinite}" + "".join(f".l{i}{{animation-delay:-{i * .18:.2f}s}}"
                                                                  for i in range(6))
              + "@keyframes sl{from{transform:translateX(30px);opacity:0}30%{opacity:1}to{transform:translateX(-60px);"
              "opacity:0}}.car{animation:cr 2.4s ease-in-out infinite}@keyframes cr{50%{translate:0 -1.5px}}")
    return "".join(out), motion


def build(theme: str, data: dict) -> dict:
    c = THEMES[theme]
    panel = "#0B1020" if theme == "dark" else "#FFFFFF"
    body = [f'<rect width="{W}" height="{H}" rx="18" fill="{c["void"]}"/>',
            _panel(0, "CHESS", "chess.com/member/venkatreacts", c, panel),
            _panel(1, "PIANO", "keys, chords, late-night practice", c, panel),
            _panel(2, "ART & CRAFT", "paint · paper · patience", c, panel),
            _panel(3, "HYPERCAR GARAGE", "Koenigsegg Jesko · side profile", c, panel)]
    ch, m1 = _chess(c, theme, data["chess_elo"])
    pi, m2 = _piano(c, theme)
    cr, m3, css3 = _craft(c, theme)
    ga, m4 = _garage(c, theme)
    body += [ch, pi, cr, ga]
    x, y = 170, 556
    body.append(f'<text x="30" y="{y + 34}" font-family="{MONO}" font-size="14" letter-spacing="2" '
                f'fill="{c["dim"]}">LANGUAGES</text><text x="30" y="{y + 54}" font-family="{MONO}" font-size="14" '
                f'fill="{c["saffron"]}">よろしく</text>')
    for lang in data["languages"]:
        w = max(len(lang["name"]) * 12, len(lang["level"]) * 8.6) + 28
        body.append(f'<rect x="{x}" y="{y}" width="{w:.0f}" height="60" rx="10" fill="{panel}" '
                    f'stroke="{c["hairline"]}"/><text x="{x + 14}" y="{y + 26}" font-family="{SANS}" font-size="17" '
                    f'font-weight="600" fill="{c["text"]}">{esc(lang["name"])}</text>'
                    f'<text x="{x + 14}" y="{y + 47}" font-family="{MONO}" font-size="14" fill="{c["cyan"]}">'
                    f'{esc(lang["level"])}</text>')
        x += w + 10
    title = (f'Side quests: chess rated {data["chess_elo"]} with an opening playing out; a piano keyboard playing a '
             f'short motif; art and craft with brush strokes painting in and an origami crane; a hypercar garage '
             f'with Koenigsegg Jesko line art. Languages: '
             + ", ".join(f'{l["name"]} ({l["level"]})' for l in data["languages"]))
    return {"eggs/sidequests": frame(W, H, "".join(body), css3, m1 + m2 + m3 + m4, title)}
