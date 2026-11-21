"""Comms buttons: glass pills with a slow shimmer travelling along a gradient border."""
from svgkit import MONO, THEMES, esc, frame

W, H = 170, 40

ICONS = {  # 16x16 line icons, original drawings
    "linkedin": '<rect x="1" y="1" width="14" height="14" rx="3"/><path d="M4.5 7v5M4.5 4.4v.2M7.5 12V7m0 2.4c0-1.5 '
                '1-2.4 2.2-2.4S11.5 8 11.5 9.4V12"/>',
    "x": '<path d="M2 2l12 12M14 2L2 14"/><path d="M5 2h-3l9 12h3z" stroke-width="1"/>',
    "mail": '<rect x="1" y="3" width="14" height="10" rx="2"/><path d="M1.5 4.5l6.5 5 6.5-5"/>',
    "resume": '<path d="M3 1h7l3 3v11H3z"/><path d="M10 1v3h3M5.5 8h5M5.5 10.5h5M5.5 6h2.5"/>',
}
LABELS = {"linkedin": "LINKEDIN", "x": "X / TWITTER", "mail": "TRANSMIT MAIL", "resume": "RÉSUMÉ.PDF"}
ACCENT = {"linkedin": "cyan", "x": "violet", "mail": "saffron", "resume": "cyan"}


def _button(key: str, theme: str) -> str:
    c = THEMES[theme]
    a = c[ACCENT[key]]
    fill = "#0E1428" if theme == "dark" else "#FFFFFF"
    body = (
        f'<defs><linearGradient id="bd" x1="0" x2="1"><stop offset="0" stop-color="{c["hairline"]}"/>'
        f'<stop offset="1" stop-color="{a}" stop-opacity=".55"/></linearGradient>'
        f'<linearGradient id="sh" x1="0" x2="1"><stop offset="0" stop-color="{a}" stop-opacity="0"/>'
        f'<stop offset=".5" stop-color="{a}"/><stop offset="1" stop-color="{a}" stop-opacity="0"/></linearGradient>'
        f'<mask id="ring"><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="19" fill="none" '
        f'stroke="#fff" stroke-width="1.5"/></mask></defs>'
        f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="19" fill="{fill}" stroke="url(#bd)"/>'
        f'<rect x="1" y="1" width="{W - 2}" height="{(H - 2) / 2}" rx="19" fill="#fff" '
        f'opacity="{".035" if theme == "dark" else ".0"}"/>'
        f'<g mask="url(#ring)"><rect class="shm" x="-60" y="0" width="60" height="{H}" fill="url(#sh)"/></g>'
        f'<g transform="translate(16 12)" fill="none" stroke="{a}" stroke-width="1.5" stroke-linecap="round" '
        f'stroke-linejoin="round">{ICONS[key]}</g>'
        f'<circle cx="{W - 16}" cy="20" r="2.5" fill="{a}" class="led"/>'
        f'<text class="lbl" x="42" y="25" font-family="{MONO}" font-size="12" font-weight="600" '
        f'letter-spacing="1.2" fill="{c["text"]}">{esc(LABELS[key])}</text>'
    )
    motion = (".shm{animation:shm 6s ease-in-out infinite}"
              "@keyframes shm{0%,55%{transform:translateX(0)}100%{transform:translateX(" + f"{W + 60}px" + ")}}"
              ".led{animation:led 2.4s ease-in-out infinite}@keyframes led{50%{opacity:.25}}")
    return frame(W, H, body, "", motion, LABELS[key].title())


def build(theme: str, data: dict) -> dict:
    return {f"buttons/{k}": _button(k, theme) for k in ICONS}
