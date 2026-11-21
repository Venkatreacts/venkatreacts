"""Comms buttons: glass pills with brand glyphs and a shimmer travelling along a gradient border."""
import icons
from svgkit import MONO, THEMES, esc, frame

H = 40
# Filled 24x24 glyphs. Brand marks from Simple Icons (CC0); LinkedIn, résumé and hire are original drawings.
DRAWN = {
    "linkedin": "M3 2h18a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V3a1 1 0 0 1 1-1zm2.5 7.5V19h3V9.5zm1.5-5"
                "a1.75 1.75 0 1 0 0 3.5 1.75 1.75 0 0 0 0-3.5zM10.5 9.5V19h3v-5c0-1.4.8-2.2 1.9-2.2s1.6.8 1.6 2.2v5h3"
                "v-5.6c0-2.9-1.6-4.1-3.6-4.1-1.5 0-2.4.7-2.9 1.4V9.5z",
    "resume": "M5 1h10l5 5v16a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V2a1 1 0 0 1 1-1zm9 1.5V7h4.5zM7 11v1.6h10V11zm0 3.5v1.6"
              "h10v-1.6zm0 3.5v1.6h6V18zM7 7.5v1.6h5V7.5z",
    "mail": "M3 4h18a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2zm0 2.6V18h18V6.6l-9 6.2z"
            "M4.2 6l7.8 5.4L19.8 6z",
    "hire": "M12 1c3.3 2.2 5 5.6 5 9.6V15l2.5 2.6V21L16 19.4h-1.5L13 22h-2l-1.5-2.6H8L4.5 21v-3.4L7 15v-4.4C7 6.6 8.7"
            " 3.2 12 1zm0 6.2a2 2 0 1 0 0 4 2 2 0 0 0 0-4z",
}
BRAND = {"x": "x"}  # mail uses a plain envelope: the address is the SRM one, not Gmail
LABELS = {"linkedin": "LINKEDIN", "x": "X / TWITTER", "mail": "TRANSMIT MAIL", "resume": "RÉSUMÉ.PDF",
          "hire": "HIRE · INTERNSHIP"}
ACCENT = {"linkedin": "cyan", "x": "violet", "mail": "saffron", "resume": "cyan", "hire": "saffron"}


def _icon(key: str, color: str) -> str:
    if key in BRAND:
        return f'<path transform="translate(14 12) scale(.6667)" fill="{color}" d="{icons.path(BRAND[key])[0]}"/>'
    return f'<path transform="translate(14 12) scale(.6667)" fill="{color}" d="{DRAWN[key]}"/>'


def _button(key: str, theme: str) -> str:
    c = THEMES[theme]
    a = c[ACCENT[key]]
    w = 220 if key == "hire" else 170
    fill = "#0E1428" if theme == "dark" else "#FFFFFF"
    if key == "hire":
        fill = "#1A1208" if theme == "dark" else "#FFF4E8"
    body = (
        f'<defs><linearGradient id="bd" x1="0" x2="1"><stop offset="0" stop-color="{c["hairline"]}"/>'
        f'<stop offset="1" stop-color="{a}" stop-opacity=".7"/></linearGradient>'
        f'<linearGradient id="sh" x1="0" x2="1"><stop offset="0" stop-color="{a}" stop-opacity="0"/>'
        f'<stop offset=".5" stop-color="{a}"/><stop offset="1" stop-color="{a}" stop-opacity="0"/></linearGradient>'
        f'<mask id="ring"><rect x="1" y="1" width="{w - 2}" height="{H - 2}" rx="19" fill="none" '
        f'stroke="#fff" stroke-width="1.5"/></mask></defs>'
        f'<rect x="1" y="1" width="{w - 2}" height="{H - 2}" rx="19" fill="{fill}" stroke="url(#bd)"/>'
        f'<rect x="1" y="1" width="{w - 2}" height="{(H - 2) / 2}" rx="19" fill="#fff" '
        f'opacity="{".04" if theme == "dark" else "0"}"/>'
        f'<g mask="url(#ring)"><rect class="shm" x="-60" y="0" width="60" height="{H}" fill="url(#sh)"/></g>'
        + _icon(key, a) +
        f'<circle cx="{w - 16}" cy="20" r="2.5" fill="{a}" class="led"/>'
        f'<text class="lbl" x="40" y="25" font-family="{MONO}" font-size="12" font-weight="600" '
        f'letter-spacing="1.1" fill="{c["text"]}">{esc(LABELS[key])}</text>'
    )
    motion = (".shm{animation:shm 6s ease-in-out infinite}"
              "@keyframes shm{0%,55%{transform:translateX(0)}100%{transform:translateX(" + f"{w + 60}px" + ")}}"
              ".led{animation:led " + ("1.1s" if key == "hire" else "2.4s") + " ease-in-out infinite}"
              "@keyframes led{50%{opacity:.2}}")
    return frame(w, H, body, "", motion, LABELS[key].title())


def build(theme: str, data: dict) -> dict:
    return {f"buttons/{k}": _button(k, theme) for k in LABELS}
