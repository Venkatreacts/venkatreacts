"""Shared theme tokens and SVG helpers for every generated asset."""
import random
from xml.sax.saxutils import escape

MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
SANS = "-apple-system, 'Segoe UI', Inter, Helvetica, Arial, sans-serif"
SERIF = "Georgia, 'Times New Roman', serif"

THEMES = {
    "dark": dict(void="#05070F", panel="#0B1020", hairline="#1C2540", text="#E6EAF2", dim="#8A94AD",
                 saffron="#FF8A1F", cyan="#4FD1C5", violet="#8B7CF6", red="#E5484D", star="#FFFFFF"),
    "light": dict(void="#F6F4EE", panel="#FFFFFF", hairline="#DAD6CB", text="#141826", dim="#5B6275",
                  saffron="#C2570A", cyan="#0F766E", violet="#5B4BC4", red="#B4232A", star="#5B6275"),
}


def esc(s: str) -> str:
    return escape(str(s), {'"': "&quot;"})


def frame(w: int, h: int, body: str, css: str, motion_css: str, title: str) -> str:
    style = css
    if motion_css:
        style += "@media (prefers-reduced-motion: no-preference){" + motion_css + "}"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{esc(title)}"><title>{esc(title)}</title>'
            f"<style>{style}</style>{body}</svg>")


def glow(theme: str, id: str, color: str, blur: float = 4) -> str:
    if theme != "dark":
        return ""
    return (f'<filter id="{id}" x="-50%" y="-50%" width="200%" height="200%">'
            f'<feGaussianBlur stdDeviation="{blur}" result="b"/>'
            f'<feFlood flood-color="{color}" flood-opacity="0.8"/><feComposite in2="b" operator="in"/>'
            f'<feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter>')


def fx(theme: str, id: str) -> str:
    """filter attribute that only applies in dark theme."""
    return f' filter="url(#{id})"' if theme == "dark" else ""


def starfield(w: int, h: int, n: int, seed: int, cls: str = "st") -> str:
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        x, y = rnd.uniform(0, w), rnd.uniform(0, h)
        r = rnd.choice((0.8, 1, 1.2, 1.6))
        out.append(f'<circle class="{cls} {cls}{i % 4}" cx="{x:.1f}" cy="{y:.1f}" r="{r}"/>')
    return "".join(out)


def dot_grid(x: float, y: float, w: float, h: float, pitch: float, r: float, cls: str) -> str:
    out = []
    yy = y
    while yy <= y + h:
        xx = x
        while xx <= x + w:
            out.append(f'<circle cx="{xx:.1f}" cy="{yy:.1f}" r="{r}"/>')
            xx += pitch
        yy += pitch
    return f'<g class="{cls}">{"".join(out)}</g>'


def hud_corners(x: float, y: float, w: float, h: float, s: float, cls: str) -> str:
    return (f'<path class="{cls}" fill="none" d="M{x} {y + s}V{y}H{x + s}M{x + w - s} {y}H{x + w}V{y + s}'
            f'M{x + w} {y + h - s}V{y + h}H{x + w - s}M{x + s} {y + h}H{x}V{y + h - s}"/>')
