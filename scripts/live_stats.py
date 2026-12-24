"""Build dist/stats.svg from the GitHub GraphQL API. Standard library only.

Usage: GITHUB_TOKEN=... python scripts/live_stats.py <login> <output.svg>
"""
import datetime as dt
import json
import os
import sys
import urllib.request
from html import escape

QUERY = """query($login:String!){user(login:$login){
  repositories(first:100,ownerAffiliations:OWNER,isFork:false,privacy:PUBLIC){totalCount nodes{
    languages(first:10,orderBy:{field:SIZE,direction:DESC}){edges{size node{name color}}}}}
  contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}
}}"""
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"


def fetch(login, token):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={"Authorization": f"Bearer {token}", "User-Agent": "profile-stats"},
    )
    with urllib.request.urlopen(req, timeout=30) as res:
        body = json.load(res)
    if body.get("errors") or not (body.get("data") or {}).get("user"):
        raise SystemExit(f"GitHub API error: {body.get('errors') or 'user not found'}")
    return body["data"]["user"]


def best_streak(days, today):
    """Return the longest run of consecutive days with a contribution."""
    best = run = 0
    for d in sorted(days, key=lambda d: d["date"]):
        if d["date"] > today:
            break
        run = run + 1 if d["contributionCount"] else 0
        best = max(best, run)
    return best


def languages(repos, top=6):
    size, color = {}, {}
    for repo in repos:
        for e in repo["languages"]["edges"]:
            name = e["node"]["name"]
            size[name] = size.get(name, 0) + e["size"]
            color[name] = e["node"]["color"] or "#DC143C"
    total = sum(size.values()) or 1
    ranked = sorted(size, key=size.get, reverse=True)[:top]
    return [(n, 100 * size[n] / total, color[n]) for n in ranked]


def render(user, today):
    cal = user["contributionsCollection"]["contributionCalendar"]
    days = [d for w in cal["weeks"] for d in w["contributionDays"]]
    best = best_streak(days, today)
    repos = user["repositories"]["nodes"]
    used = {e["node"]["name"] for repo in repos for e in repo["languages"]["edges"]}
    tiles = [
        (cal["totalContributions"], "CONTRIBUTIONS", "last 12 months"),
        (best, "BEST STREAK", "day in a row" if best == 1 else "days in a row"),
        (user["repositories"]["totalCount"], "PUBLIC REPOS", "original work"),
        (len(used), "LANGUAGES", "across public repos"),
    ]
    out = []
    for i, (value, label, sub) in enumerate(tiles):
        x, cx = i * 253.5, i * 253.5 + 119.75
        out.append(
            f'<rect x="{x + 1}" y="1" width="237.5" height="118" rx="12" fill="url(#bg)" stroke="url(#bd)" stroke-width="1.5"/>'
            f'<ellipse class="glow" cx="{cx}" cy="44" rx="100" ry="40" fill="url(#gl)" style="animation-delay:{abs(i - 1.5) * 0.3:.2f}s"/>'
            f'<rect class="trace" x="{x + 1.5}" y="1.5" width="236.5" height="117" rx="12" pathLength="1000"/>'
            f'<text x="{cx}" y="54" text-anchor="middle" font-size="34" font-weight="800" fill="#FF1744">{value:,}</text>'
            f'<text x="{cx}" y="80" text-anchor="middle" font-size="14" font-weight="700" fill="#F0F0F0">{label}</text>'
            f'<text x="{cx}" y="100" text-anchor="middle" font-size="12" fill="#9AA3AD">{escape(sub)}</text>'
        )
    out.append('<rect x="1" y="134" width="998" height="105" rx="12" fill="url(#bg)" stroke="url(#bd)" stroke-width="1.5"/>')
    langs, x = languages(repos), 24.0
    shown = sum(p for _, p, _ in langs) or 1
    for i, (name, pct, color) in enumerate(langs):
        w = 952 * pct / shown
        out.append(f'<rect class="bar" x="{x:.1f}" y="158" width="{w:.1f}" height="14" fill="{color}"/>')
        cx = 24 + 952 / len(langs) * (i + 0.5)
        label = f"{name} {pct:.1f}%"
        size = min(13, 138 / (len(label) * 0.6))
        half = len(label) * size * 0.3
        out.append(
            f'<circle cx="{cx - half - 6:.1f}" cy="207" r="5" fill="{color}"/>'
            f'<text x="{cx + 6:.1f}" y="211.5" text-anchor="middle" font-size="{size:.1f}" fill="#C9D1D9">{escape(label)}</text>'
        )
        x += w
    title = "; ".join(f"{label.lower()}: {value}" for value, label, _ in tiles)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="240" viewBox="0 0 1000 240" role="img" aria-label="{title}">'
        f"<title>{title}</title><style>text{{font-family:{MONO}}}"
        "@keyframes in{from{transform:scaleX(0)}}.bar{transform-origin:24px 0;animation:in 1.6s ease-out}"
        "@keyframes trace{to{stroke-dashoffset:-1000}}@keyframes glow{0%,100%{opacity:.4}50%{opacity:1}}"
        ".trace{fill:none;stroke:#FF1744;stroke-width:2;stroke-linecap:round;stroke-dasharray:70 430;animation:trace 8s linear infinite}"
        ".glow{animation:glow 4s ease-in-out infinite}"
        "@media (prefers-reduced-motion:reduce){.bar,.glow{animation:none}.trace{display:none}}</style>"
        '<defs><linearGradient id="bg" x2="1" y2="1"><stop stop-color="#0D0507"/><stop offset=".5" stop-color="#1A060C"/><stop offset="1" stop-color="#0D0507"/></linearGradient>'
        '<linearGradient id="bd" x2="1" y2="1"><stop stop-color="#7A1A30"/><stop offset=".5" stop-color="#2A0E16"/><stop offset="1" stop-color="#7A1A30"/></linearGradient>'
        '<radialGradient id="gl"><stop stop-color="#DC143C" stop-opacity=".34"/><stop offset="1" stop-color="#DC143C" stop-opacity="0"/></radialGradient></defs>'
        + "".join(out) + "</svg>"
    )


if __name__ == "__main__":
    login, path = sys.argv[1:3]
    svg = render(fetch(login, os.environ["GITHUB_TOKEN"]), dt.datetime.now(dt.timezone.utc).date().isoformat())
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(svg)
