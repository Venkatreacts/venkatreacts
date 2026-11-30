"""Daily telemetry card: GitHub GraphQL -> assets/live/telemetry-{dark,light}.svg.

Run by .github/workflows/telemetry.yml.  Needs GITHUB_TOKEN.  On any failure it exits 1 and
leaves the previous SVGs untouched.
"""
import argparse
import json
import os
import sys
import urllib.request
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from svgkit import MONO, SANS, THEMES, esc, frame, hud_corners  # noqa: E402

ROOT = HERE.parent
W, H = 1000, 300

QUERY = """query($login:String!){user(login:$login){
 contributionsCollection{totalCommitContributions contributionCalendar{weeks{contributionDays{contributionCount date}}}}
 pullRequests{totalCount}
 repositories(first:100,ownerAffiliations:OWNER,isFork:false,privacy:PUBLIC){totalCount nodes{stargazerCount
  languages(first:5,orderBy:{field:SIZE,direction:DESC}){edges{size node{name}}}}}}}"""


def streak(days: list, today: date) -> int:
    counts = dict(days)
    d = today if counts.get(today, 0) > 0 else today - timedelta(days=1)
    n = 0
    while counts.get(d, 0) > 0:
        n += 1
        d -= timedelta(days=1)
    return n


def fetch(login: str, token: str) -> dict:
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json",
                 "User-Agent": "profile-telemetry"})
    with urllib.request.urlopen(req, timeout=30) as r:
        payload = json.load(r)
    if payload.get("errors") or not payload.get("data", {}).get("user"):
        raise RuntimeError(f"GraphQL error: {payload.get('errors')}")
    u = payload["data"]["user"]
    cc = u["contributionsCollection"]
    days = [(date.fromisoformat(d["date"]), d["contributionCount"])
            for w in cc["contributionCalendar"]["weeks"] for d in w["contributionDays"]]
    sizes = {}
    for repo in u["repositories"]["nodes"]:
        for e in repo["languages"]["edges"]:
            sizes[e["node"]["name"]] = sizes.get(e["node"]["name"], 0) + e["size"]
    total = sum(sizes.values()) or 1
    langs = sorted(((k, v / total) for k, v in sizes.items()), key=lambda kv: -kv[1])[:5]
    return dict(commits_year=cc["totalCommitContributions"], prs=u["pullRequests"]["totalCount"],
                stars=sum(r["stargazerCount"] for r in u["repositories"]["nodes"]),
                repos=u["repositories"]["totalCount"], streak=streak(days, datetime.now(timezone.utc).date()),
                langs=langs)


def render(stats: dict, theme: str, now: datetime) -> str:
    c = THEMES[theme]
    start = date.fromisoformat(json.loads((ROOT / "data" / "profile.json").read_text(encoding="utf-8"))
                               ["education"]["start"])
    elapsed = (now.date() - start).days
    tiles = [("COMMITS · 12 MO", stats["commits_year"], c["saffron"]), ("PULL REQUESTS", stats["prs"], c["cyan"]),
             ("STARS EARNED", stats["stars"], c["violet"]), ("PUBLIC REPOS", stats["repos"], c["cyan"]),
             ("STREAK · DAYS", stats["streak"], c["saffron"])]
    panel = "#0B1020" if theme == "dark" else "#FFFFFF"
    body = [f'<rect width="{W}" height="{H}" rx="18" fill="{c["void"]}"/>',
            f'<text x="28" y="40" font-family="{MONO}" font-size="14" letter-spacing="2" fill="{c["dim"]}">'
            f'LIVE TELEMETRY · DOWNLINK {now:%Y-%m-%d} {now:%H:%M} UTC</text>',
            f'<text x="{W - 28}" y="40" text-anchor="end" font-family="{MONO}" font-size="14" fill="{c["saffron"]}">'
            f'MISSION ELAPSED T+{elapsed} DAYS</text>',
            f'<circle class="live" cx="{W - 28 - 268}" cy="35" r="4" fill="{c["red"]}"/>']
    tw = (W - 56 - 4 * 12) / 5
    for i, (label, val, col) in enumerate(tiles):
        x = 28 + i * (tw + 12)
        body.append(f'<rect x="{x:.1f}" y="60" width="{tw:.1f}" height="110" rx="10" fill="{panel}" '
                    f'stroke="{c["hairline"]}"/>' + hud_corners(x + 5, 65, tw - 10, 100, 9, "hc")
                    + f'<text x="{x + 18:.1f}" y="128" font-family="{SANS}" font-size="40" font-weight="700" '
                    f'fill="{col}">{esc(val)}</text><text x="{x + 18:.1f}" y="154" font-family="{MONO}" '
                    f'font-size="14" fill="{c["dim"]}">{label}</text>')
    # dotted language bar
    body.append(f'<text x="28" y="210" font-family="{MONO}" font-size="14" letter-spacing="2" fill="{c["dim"]}">'
                f'LANGUAGE SPECTRUM</text>')
    cols = [c["saffron"], c["cyan"], c["violet"], c["red"], c["dim"]]
    dots, slots, x = [], 120, 28
    pitch = (W - 56) / slots
    k = 0
    for i, (name, frac) in enumerate(stats["langs"]):
        if x + len(name) * 8.6 + 60 > W - 28:  # legend full; dots still show the share
            break
        n = max(1, round(frac * slots))
        for _ in range(n):
            if k < slots:
                dots.append(f'<circle cx="{28 + k * pitch + pitch / 2:.1f}" cy="232" r="3" fill="{cols[i % 5]}"/>')
                k += 1
        body.append(f'<circle cx="{x + 5}" cy="268" r="5" fill="{cols[i % 5]}"/><text x="{x + 16}" y="273" '
                    f'font-family="{MONO}" font-size="14" fill="{c["text"]}">{esc(name)} {frac:.0%}</text>')
        x += len(name) * 8.6 + 80
    body.append("".join(dots))
    css = f".hc{{stroke:{c['dim']};stroke-width:1.2}}"
    motion = ".live{animation:lv 1.4s ease-in-out infinite}@keyframes lv{50%{opacity:.2}}"
    title = (f"Live GitHub telemetry {now:%Y-%m-%d}: " + ", ".join(f"{l} {v}" for l, v, _ in tiles)
             + f"; mission elapsed {elapsed} days")
    return frame(W, H, "".join(body), css, motion, title)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(ROOT / "assets" / "live"))
    ap.add_argument("--login", default="Venkatreacts")
    args = ap.parse_args(argv)
    token = os.environ.get("GITHUB_TOKEN", "")
    if not token:
        print("GITHUB_TOKEN missing", file=sys.stderr)
        return 1
    try:
        stats = fetch(args.login, token)
        now = datetime.now(timezone.utc)
        svgs = {t: render(stats, t, now) for t in ("dark", "light")}
    except Exception as e:  # keep previous SVGs on any failure
        print(f"telemetry failed: {e}", file=sys.stderr)
        return 1
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    for t, s in svgs.items():
        (out / f"telemetry-{t}.svg").write_text(s, encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
