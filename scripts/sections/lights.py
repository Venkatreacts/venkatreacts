"""Wall relay: string lights over a painted alphabet; bulbs flash out a message letter by letter."""
from svgkit import SERIF, MONO, THEMES, esc, frame

W, H = 1000, 300
SEQ = "HIRE ME  RUN CODE  "
SLOT = 0.55  # seconds per character
ROWS = ["ABCDEFGHI", "JKLMNOPQR", "STUVWXYZ"]
BULB = ["#FF4D4D", "#FFC93C", "#3CDB7A", "#4DA3FF", "#FF6FD8"]


def _keyframes(ch: str) -> str:
    n = len(SEQ)
    frames = ["0%{opacity:.28}"]
    for i, s in enumerate(SEQ):
        if s == ch:
            a, b = i / n * 100, (i + 0.8) / n * 100
            frames += [f"{a:.2f}%{{opacity:1}}", f"{b:.2f}%{{opacity:.28}}"]
    frames.append("100%{opacity:.28}")
    return f"@keyframes k{ch}{{{''.join(frames)}}}"


def build(theme: str, data: dict) -> dict:
    c = THEMES[theme]
    wall = "#140E0B" if theme == "dark" else "#EFE4CF"
    paint = "#D9CFC2" if theme == "dark" else "#2A1D14"
    body = [
        f'<defs><radialGradient id="halo"><stop offset="0" stop-color="#fff" stop-opacity=".9"/>'
        f'<stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
        f'<pattern id="paper" width="22" height="22" patternUnits="userSpaceOnUse">'
        f'<path d="M0 11h22M11 0v22" stroke="{paint}" stroke-opacity=".05"/></pattern></defs>',
        f'<rect width="{W}" height="{H}" rx="18" fill="{wall}"/>',
        f'<rect width="{W}" height="{H}" rx="18" fill="url(#paper)"/>',
        f'<g data-seq="{esc(SEQ.strip())}">',
    ]
    k = 0
    for r, row in enumerate(ROWS):
        y = 52 + r * 84
        x0 = 90 + (60 if len(row) < 9 else 0)
        xs = [x0 + i * 102 for i in range(len(row))]
        wire = "M40 %d " % (y - 6) + " ".join(f"Q{x - 51} {y + 10} {x} {y - 6}" for x in xs) + f" Q{W - 40} {y + 10} {W - 40} {y - 6}"
        body.append(f'<path d="{wire}" fill="none" stroke="{"#5A4A3A" if theme == "dark" else "#2B2B2B"}" stroke-width="2"/>')
        for x, ch in zip(xs, row):
            col = BULB[k % len(BULB)]
            k += 1
            body.append(
                f'<g class="bulb b-{ch}"><circle cx="{x}" cy="{y + 12}" r="22" fill="url(#halo)" opacity=".55"/>'
                f'<circle cx="{x}" cy="{y + 12}" r="22" fill="{col}" opacity=".35"/>'
                f'<rect x="{x - 4}" y="{y - 4}" width="8" height="7" rx="1.5" fill="#3A3A3A"/>'
                f'<ellipse cx="{x}" cy="{y + 12}" rx="7" ry="10" fill="{col}"/></g>'
                f'<text x="{x}" y="{y + 60}" text-anchor="middle" font-family="{SERIF}" font-size="30" '
                f'font-style="italic" font-weight="700" fill="{paint}" opacity=".85">{ch}</text>'
            )
    body.append("</g>")
    body.append(f'<text x="{W - 24}" y="{H - 14}" text-anchor="end" font-family="{MONO}" font-size="14" '
                f'fill="{c["red"]}" letter-spacing="2">WALL RELAY · {esc(SEQ.strip())}</text>')
    total = len(SEQ) * SLOT
    css = ".bulb{opacity:.85}"
    motion = ".bulb{opacity:.28}" + "".join(
        f".b-{ch}{{animation:k{ch} {total:.2f}s steps(1) infinite}}{_keyframes(ch)}"
        for ch in sorted(set(SEQ.replace(" ", ""))))
    return {"eggs/lights": frame(W, H, "".join(body), css, motion,
                                 "A wall of string lights over a painted alphabet, blinking out HIRE ME and RUN CODE")}
