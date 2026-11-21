"""The black notebook: a line writes itself, rules follow, an apple rolls past."""
from svgkit import MONO, SERIF, THEMES, esc, frame

W, H = 1000, 360
LINE = "cardio_risk_model.fit()  — cause of success: held-out validation"
NUMERALS = ["I", "II", "III", "IV", "V", "VI"]


def apple_shape(cls: str = "") -> str:
    """48x48 apple centred on (0,0)."""
    return (f'<g class="{cls}"><path fill="#D7262E" d="M0 -10C-6 -16 -18 -14 -19 -2C-20 10 -11 20 -4 19'
            f'C-2 18 2 18 4 19C11 20 20 10 19 -2C18 -14 6 -16 0 -10Z"/>'
            f'<path fill="#FF7A7A" opacity=".55" d="M-12 -6C-14 -2 -13 4 -10 8C-12 2 -11 -2 -8 -6Z"/>'
            f'<path stroke="#5A3A1E" stroke-width="2.5" stroke-linecap="round" d="M0 -10C0 -15 2 -19 4 -21"/>'
            f'<path fill="#3CB371" d="M3 -17C8 -22 14 -21 16 -18C11 -14 6 -14 3 -17Z"/></g>')


def build(theme: str, data: dict) -> dict:
    c = THEMES[theme]
    page = "#0A0A0C"
    ink = "#EDEDED"
    lw = len(LINE) * 11.2
    body = [
        f'<rect width="{W}" height="{H}" rx="14" fill="{page}" stroke="{c["hairline"]}"/>',
        "".join(f'<path d="M24 {y}H{W - 24}" stroke="#1C1C22"/>' for y in range(70, H - 40, 32)),
        f'<path d="M80 18V{H - 18}" stroke="#4A1418"/>',
        f'<text x="100" y="48" font-family="{SERIF}" font-size="18" letter-spacing="6" fill="#9A9AA2">'
        f'RULES OF THE NOTEBOOK</text>',
        f'<text x="{W - 30}" y="48" text-anchor="end" font-family="{MONO}" font-size="14" fill="{c["red"]}">'
        f'HOW TO USE IT · v1</text>',
        f'<clipPath id="wr"><rect class="wr" x="100" y="72" width="{lw:.0f}" height="40"/></clipPath>',
        f'<text clip-path="url(#wr)" x="100" y="100" font-family="{SERIF}" font-size="22" font-style="italic" '
        f'fill="{ink}">{esc(LINE)}</text>',
        f'<circle class="nib" cx="100" cy="98" r="3" fill="{c["red"]}"/>',
    ]
    for i, rule in enumerate(data["rules"]):
        body.append(f'<text class="rule" x="100" y="{150 + i * 34}" font-family="{SERIF}" font-size="17" '
                    f'fill="#C9C9CF"><tspan fill="{c["red"]}" font-weight="700">{NUMERALS[i]}.</tspan> '
                    f'{esc(rule)}</text>')
    body.append(f'<g transform="translate(0 {H - 30})"><g class="roll"><g class="spin">'
                f'{apple_shape("apple")}</g></g></g>')
    motion = (".wr{animation:wr 9s steps(60) infinite}"
              "@keyframes wr{0%{width:0}55%,100%{width:%spx}}".replace("%s", f"{lw:.0f}")
              + ".nib{animation:nib 9s steps(60) infinite}"
              "@keyframes nib{0%{transform:translateX(0);opacity:1}55%{transform:translateX(" + f"{lw:.0f}px"
              + ");opacity:1}56%,100%{opacity:0}}"
              ".roll{animation:roll 12s linear infinite}@keyframes roll{from{transform:translateX(-40px)}"
              f"to{{transform:translateX({W + 40}px)}}}}"
              ".spin{animation:spin 2s linear infinite}@keyframes spin{to{transform:rotate(360deg)}}")
    css = ".roll{transform:translateX(930px)}"
    title = "A black notebook. " + LINE + ". Rules: " + " ".join(data["rules"])
    return {"eggs/notebook": frame(W, H, "".join(body), css, motion, title)}


def apple(theme: str, data: dict) -> dict:
    return {"eggs/apple": frame(48, 48, f'<g transform="translate(24 26)">{apple_shape()}</g>', "", "",
                                "red apple")}
