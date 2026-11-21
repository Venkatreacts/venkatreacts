"""Section dividers: an orbit hairline with a code label and a small craft gliding along it."""
from svgkit import MONO, THEMES, esc, frame

W, H = 1000, 46
TITLES = ["IDENTITY", "THE LAB", "MISSION LOG", "PUBLICATIONS", "OBSERVATORY", "WINS", "SYSTEMS", "TELEMETRY",
          "ARCADE", "THE OTHER SIDE"]


def _divider(i: int, title: str, theme: str) -> str:
    c = THEMES[theme]
    label = f"{i:02d} // {title}"
    lw = len(label) * 9.2 + 20
    body = (f'<path d="M0 30 Q500 14 1000 30" fill="none" stroke="{c["hairline"]}" stroke-width="1.2"/>'
            f'<path d="M0 30 Q500 14 1000 30" fill="none" stroke="{c["saffron"]}" stroke-width="1.6" '
            f'stroke-dasharray="2 10" opacity=".7"/>'
            f'<rect x="0" y="6" width="{lw:.0f}" height="24" rx="4" fill="{c["void"]}"/>'
            f'<text x="10" y="24" font-family="{MONO}" font-size="15" font-weight="700" letter-spacing="1.5" '
            f'fill="{c["saffron"]}">{esc(label)}</text>'
            f'<g class="craft"><circle cx="0" cy="0" r="3.2" fill="{c["cyan"]}"/>'
            f'<path d="M-9 0h5M4 0h5" stroke="{c["cyan"]}" stroke-width="1.6"/></g>'
            f'<text x="{W - 4}" y="24" text-anchor="end" font-family="{MONO}" font-size="14" '
            f'fill="{c["dim"]}">◆ VNK</text>')
    css = ".craft{offset-path:path('M0 30 Q500 14 1000 30');offset-distance:62%}"
    motion = (".craft{animation:fly " + f"{14 + i}s" + " linear infinite}"
              "@keyframes fly{from{offset-distance:" + f"{lw / 10:.0f}%" + "}to{offset-distance:96%}}")
    return frame(W, H, body, css, motion, f"Section {label}")


def build(theme: str, data: dict) -> dict:
    return {f"dividers/{i:02d}": _divider(i, t, theme) for i, t in enumerate(TITLES, 1)}
