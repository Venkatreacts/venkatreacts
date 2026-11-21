"""Footer: a spacecraft beams a signal home; dot-matrix sign-off."""
import dotfont
from svgkit import MONO, THEMES, frame, glow, fx, starfield

W, H = 1000, 230


def build(theme: str, data: dict) -> dict:
    c = THEMES[theme]
    sign = "KEEP LOOKING UP"
    pitch = 4.2
    sw = dotfont.width(sign, pitch)
    g, _ = dotfont.render(sign, (W - sw) / 2, 150, pitch, 1.6, "sign")
    body = [
        f'<defs>{glow(theme, "fg", c["cyan"], 3)}<radialGradient id="earth" cx="35%" cy="35%">'
        f'<stop offset="0" stop-color="#6FB8FF"/><stop offset=".7" stop-color="#1F5FAF"/>'
        f'<stop offset="1" stop-color="#0B2A55"/></radialGradient></defs>',
        f'<rect width="{W}" height="{H}" rx="18" fill="{c["void"]}"/>',
        f'<g fill="{c["star"]}" opacity=".6">{starfield(W, H, 90, 5)}</g>',
        # spacecraft
        f'<g transform="translate(120 80)" stroke="{c["text"]}" stroke-width="1.6" fill="none">'
        f'<rect x="-12" y="-10" width="24" height="20" rx="3" fill="{c["panel"]}"/>'
        f'<path d="M-12 0H-50M12 0H50"/>'
        f'<rect x="-82" y="-9" width="32" height="18" fill="{c["violet"]}" fill-opacity=".35"/>'
        f'<rect x="50" y="-9" width="32" height="18" fill="{c["violet"]}" fill-opacity=".35"/>'
        f'<path d="M-18 -26Q0 -6 18 -26" stroke="{c["saffron"]}" stroke-width="2"/><path d="M0 -10V-18"/></g>',
        # earth
        f'<g transform="translate(880 80)"><circle r="34" fill="url(#earth)"/>'
        f'<path d="M-20 -14c8 -4 14 2 10 8s-14 4-10-8zM6 6c8-2 16 4 10 12s-16-2-10-12z" fill="#3FA66B" '
        f'opacity=".85"/><ellipse rx="48" ry="12" fill="none" stroke="{c["hairline"]}" '
        f'transform="rotate(-15)"/></g>',
        f'<path d="M150 70L840 80" stroke="{c["cyan"]}" stroke-opacity=".25" stroke-dasharray="2 8"/>',
        "".join(f'<circle class="pulse p{i}" cx="150" cy="70" r="6" fill="none" stroke="{c["cyan"]}" '
                f'stroke-width="2"{fx(theme, "fg")}/>' for i in range(3)),
        f'<g fill="{c["text"]}" aria-label="{sign}">{g}</g>',
        f'<text x="{W / 2}" y="206" text-anchor="middle" font-family="{MONO}" font-size="14" letter-spacing="2" '
        f'fill="{c["dim"]}">mischief managed · signal acquired · {data["login"].lower()} · end of transmission</text>',
    ]
    css = ".pulse{opacity:0}"
    motion = (".pulse{animation:pl 4.5s linear infinite}.p1{animation-delay:1.5s}.p2{animation-delay:3s}"
              "@keyframes pl{0%{opacity:0;transform:translate(0,0)}10%{opacity:1}"
              "90%{opacity:1;transform:translate(690px,10px)}100%{opacity:0;transform:translate(700px,10px)}}"
              ".sign{animation:sg 6s ease-in-out infinite}@keyframes sg{50%{opacity:.55}}")
    return {"footer/footer": frame(W, H, "".join(body), css, motion,
                                   "A spacecraft sends a signal home to Earth. KEEP LOOKING UP.")}
