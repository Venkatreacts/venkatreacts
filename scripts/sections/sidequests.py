"""Side quests: a 4-move chess loop, the 1900 rating in dot-matrix, and a language strip."""
import dotfont
from svgkit import MONO, SANS, THEMES, esc, frame

W, H = 1000, 310
CELL, BX, BY = 26, 30, 36
FILES = "abcdefgh"
START = {"e2": "♙", "d1": "♕", "e7": "♟", "b8": "♞", "e1": "♔", "e8": "♚", "f1": "♗", "g8": "♞"}
MOVES = [("e2", "e4"), ("e7", "e5"), ("d1", "h5"), ("b8", "c6")]


def _xy(sq: str) -> tuple:
    return BX + FILES.index(sq[0]) * CELL, BY + (8 - int(sq[1])) * CELL


def build(theme: str, data: dict) -> dict:
    c = THEMES[theme]
    light_sq, dark_sq = ("#2A3350", "#141A30") if theme == "dark" else ("#EFE8DA", "#C9BFA8")
    body = [f'<rect width="{W}" height="{H}" rx="18" fill="{c["void"]}"/>']
    for r in range(8):
        for f in range(8):
            body.append(f'<rect x="{BX + f * CELL}" y="{BY + r * CELL}" width="{CELL}" height="{CELL}" '
                        f'fill="{light_sq if (r + f) % 2 == 0 else dark_sq}"/>')
    moving = {a: i for i, (a, _) in enumerate(MOVES)}
    motion = []
    for sq, piece in START.items():
        x, y = _xy(sq)
        white = piece in "♙♕♔♗"
        fill = "#FFFFFF" if white else "#111111"
        stroke = "#111111" if white else "#FFFFFF"
        cls = f' class="mv m{moving[sq]}"' if sq in moving else ""
        body.append(f'<text{cls} x="{x + CELL / 2}" y="{y + CELL - 5}" text-anchor="middle" font-family="{SANS}" '
                    f'font-size="22" fill="{fill}" stroke="{stroke}" stroke-width=".6">{piece}</text>')
    for i, (a, b) in enumerate(MOVES):
        (x1, y1), (x2, y2) = _xy(a), _xy(b)
        dx, dy = x2 - x1, y2 - y1
        s, e = 10 + i * 18, 18 + i * 18
        motion.append(f".m{i}{{animation:m{i} 9s ease-in-out infinite}}@keyframes m{i}{{0%,{s}%{{transform:none}}"
                      f"{e}%,92%{{transform:translate({dx}px,{dy}px)}}100%{{transform:none}}}}")
    body.append(f'<text x="{BX}" y="{BY + 8 * CELL + 22}" font-family="{MONO}" font-size="14" fill="{c["dim"]}">'
                f'1.e4 e5 2.Qh5 Nc6 …</text>')
    # rating
    g, w = dotfont.render(str(data["chess_elo"]), 300, 50, 7, 2.8, "elo")
    body.append(f'<g fill="{c["saffron"]}" aria-label="{data["chess_elo"]}">{g}</g>')
    body.append(f'<text x="300" y="130" font-family="{MONO}" font-size="14" letter-spacing="2" fill="{c["dim"]}">'
                f'CHESS ELO · {data["chess_elo"]}</text>')
    # languages strip
    x, y = 300, 168
    body.append(f'<text x="{x}" y="{y - 12}" font-family="{MONO}" font-size="14" letter-spacing="2" '
                f'fill="{c["dim"]}">LANGUAGES · よろしく</text>')
    for i, lang in enumerate(data["languages"]):
        if i == 3:
            x, y = 300, y + 64
        w = max(len(lang["name"]) * 12, len(lang["level"]) * 8.6) + 28
        body.append(f'<rect x="{x}" y="{y}" width="{w:.0f}" height="56" rx="10" fill="none" '
                    f'stroke="{c["hairline"]}"/><text x="{x + 14}" y="{y + 25}" font-family="{SANS}" font-size="17" '
                    f'font-weight="600" fill="{c["text"]}">{esc(lang["name"])}</text>'
                    f'<text x="{x + 14}" y="{y + 45}" font-family="{MONO}" font-size="14" fill="{c["cyan"]}">'
                    f'{esc(lang["level"])}</text>')
        x += w + 10
    title = (f'Side quests: chess rated {data["chess_elo"]}; languages: '
             + ", ".join(f'{l["name"]} ({l["level"]})' for l in data["languages"]))
    return {"eggs/sidequests": frame(W, H, "".join(body), "", "".join(motion), title)}
