"""T-0 terminal: a mission-control shell session that types itself, ending in `$ lumos`."""
from svgkit import MONO, THEMES, esc, frame

W, LH, TOP = 1000, 27, 78
LOOP = 13.0


def _lines(data: dict) -> list:
    e = data["education"]
    wins = [a for a in data["awards"] if a["tier"] in ("winner", "medal", "top")][:4]
    return [
        ("cmd", "$ whoami"),
        ("out", f'{data["name"].lower()} · "{data["short"].lower()}" · {data["location"].lower()}'),
        ("cmd", "$ cat status.txt"),
        ("out", f'{e["degree"]} · {e["year_label"]} · {e["class_of"]}'),
        ("cmd", "$ ./now --researching"),
        *[("acc", f"→ {n}") for n in data["now"]],
        ("cmd", "$ ls awards/"),
        ("win", "  ".join(f'{a["label"].split()[0]}_{a["result"].replace(" ", "")}' for a in wins)),
        ("cmd", "$ lumos"),
        ("lum", "✦ the terminal glows. the night shift begins."),
    ]


def build(theme: str, data: dict) -> dict:
    c = THEMES[theme]
    lines = _lines(data)
    H = TOP + LH * (len(lines) + 1) + 24
    colors = {"cmd": c["text"], "out": c["dim"], "acc": c["cyan"], "win": c["saffron"], "lum": c["violet"]}
    win = "#080C18" if theme == "dark" else "#FFFFFF"
    warm = "#3A2A10" if theme == "dark" else "#FFE9B8"
    body = [
        f'<defs><radialGradient id="lum" cx="22%" cy="85%" r="85%"><stop offset="0" stop-color="{warm}"/>'
        f'<stop offset="1" stop-color="{warm}" stop-opacity="0"/></radialGradient></defs>',
        f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="14" fill="{win}" stroke="{c["hairline"]}"/>',
        f'<rect class="glow" x="1" y="1" width="{W - 2}" height="{H - 2}" rx="14" fill="url(#lum)"/>',
        f'<path d="M1 44H{W - 1}" stroke="{c["hairline"]}"/>',
        *[f'<circle cx="{28 + i * 20}" cy="23" r="6" fill="{col}"/>'
          for i, col in enumerate(("#FF5F57", "#FEBC2E", "#28C840"))],
        f'<text x="{W / 2}" y="28" text-anchor="middle" font-family="{MONO}" font-size="14" fill="{c["dim"]}">'
        f'venky@mission-control: ~</text>',
        f'<text x="{W - 24}" y="28" text-anchor="end" font-family="{MONO}" font-size="14" fill="{c["saffron"]}">'
        f'● REC</text>',
    ]
    n = len(lines)
    step = 0.62 * LOOP / n / LOOP * 100  # % of loop per line; typing occupies ~62% of the loop
    motion = []
    for i, (kind, txt) in enumerate(lines):
        y = TOP + i * LH
        weight = ' font-weight="700"' if kind == "cmd" else ""
        prompt = ""
        if kind == "cmd":
            prompt = f'<tspan fill="{c["saffron"]}">$</tspan>'
            txt_rest = esc(txt[1:])
        else:
            txt_rest = esc(txt)
        body.append(f'<text class="ln l{i}" x="28" y="{y}" font-family="{MONO}" font-size="17"{weight} '
                    f'fill="{colors[kind]}">{prompt}{txt_rest}</text>')
        a = i * step
        motion.append(f".l{i}{{animation:l{i} {LOOP}s steps(1) infinite}}"
                      f"@keyframes l{i}{{0%,{a:.2f}%{{opacity:0}}{a + 0.01:.2f}%,97%{{opacity:1}}100%{{opacity:0}}}}")
    cy = TOP + n * LH
    body.append(f'<text x="28" y="{cy}" font-family="{MONO}" font-size="17" fill="{c["saffron"]}">$ '
                f'<tspan class="cur" fill="{c["text"]}">▍</tspan></text>')
    lum = (n - 1) * step
    motion.append(".cur{animation:cur 1s steps(1) infinite}@keyframes cur{50%{opacity:0}}"
                  f".glow{{animation:glow {LOOP}s ease-out infinite}}"
                  f"@keyframes glow{{0%,{lum:.1f}%{{opacity:0}}{lum + 8:.1f}%,95%{{opacity:1}}100%{{opacity:0}}}}")
    title = "Terminal session: " + " / ".join(t for _, t in lines)
    return {"terminal/terminal": frame(W, H, "".join(body), ".glow{opacity:.7}", "".join(motion), title)}
