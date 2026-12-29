"""Draws assets/activity-{light,dark}.svg from the GitHub contribution calendar.

Runs daily in .github/workflows/activity.yml. Standard library only.

    GITHUB_TOKEN=... python3 scripts/activity.py AlvaroKumaira
    python3 scripts/activity.py --data days.json      # {"total": n, "days": [[date, n], ...]}

If the data cannot be read, it exits with an error and leaves the old chart alone.
"""

import json
import os
import sys
import urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FONT = json.loads((Path(__file__).parent / "glyphs.json").read_text(encoding="utf-8"))

THEMES = {
    "light": {"bg": "#ffffff", "line": "#d1d9e0", "ink": "#1f2328", "mute": "#59636e", "bar": "#1a7f37"},
    "dark": {"bg": "#0d1117", "line": "#3d444d", "ink": "#f0f6fc", "mute": "#9198a1", "bar": "#3fb950"},
}

WIDTH, HEIGHT = 1200, 340
LEFT, RIGHT = 56, 1144
TOP, BASE = 156, 280
WEEKS = 52
BAR = 15

QUERY = """query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}"""


def fetch(login):
    body = json.dumps({"query": QUERY, "variables": {"login": login}}).encode()
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=body,
        headers={
            "Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}",
            "Content-Type": "application/json",
            "User-Agent": login,
        },
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        payload = json.load(response)
    if payload.get("errors"):
        sys.exit(f"GitHub API error: {payload['errors']}")
    calendar = payload["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    days = [
        [day["date"], day["contributionCount"]]
        for week in calendar["weeks"]
        for day in week["contributionDays"]
    ]
    return calendar["totalContributions"], days


def text(value, size, x, y, fill, anchor="start"):
    """Text as outlines, so it looks the same on every device."""
    scale = size / FONT["unitsPerEm"]
    step = FONT["advance"] * scale
    if anchor == "end":
        x -= step * len(value)
    uses = "".join(
        f'<use href="#g{ord(char)}" x="{i * FONT["advance"]}"/>'
        for i, char in enumerate(value)
        if char != " "
    )
    return f'<g fill="{fill}" transform="translate({x:.1f} {y}) scale({scale:.4f})">{uses}</g>'


def column(x, height):
    """A bar with a rounded top and a square base."""
    r = min(4, height)
    return (
        f"M{x:.1f} {BASE}v{-(height - r):.1f}q0 {-r:.1f} {r:.1f} {-r:.1f}"
        f"h{BAR - 2 * r:.1f}q{r:.1f} 0 {r:.1f} {r:.1f}v{height - r:.1f}z"
    )


def draw(total, days, theme):
    color = THEMES[theme]
    days = days[-WEEKS * 7:]
    weeks = [days[i:i + 7] for i in range(0, len(days), 7)]
    sums = [sum(count for _, count in week) for week in weeks]
    peak = max(sums)
    active = sum(1 for _, count in days if count)
    step = (RIGHT - LEFT + (RIGHT - LEFT - BAR * len(weeks)) / (len(weeks) - 1)) / len(weeks)

    bars, months, last_label = "", "", -99
    for i, (week, value) in enumerate(zip(weeks, sums)):
        x = LEFT + i * step
        if value:
            bars += column(x, max(3, (BASE - TOP) * value / peak))
        first = next((date.fromisoformat(d) for d, _ in week if d.endswith("-01")), None)
        if first and i <= len(weeks) - 3 and i - last_label >= 3:
            months += text(first.strftime("%b"), 26, x, BASE + 36, color["mute"])
            last_label = i

    at = sums.index(peak)
    label = f"busiest week: {peak}"
    label_width = len(label) * FONT["advance"] * 26 / FONT["unitsPerEm"]
    bar_right = LEFT + at * step + BAR
    label_x = max(bar_right, LEFT + label_width)

    # The API can count slightly fewer private contributions than the profile page,
    # so the headline is rounded down to the nearest hundred.
    headline = f"{total // 100 * 100:,}+" if total >= 100 else str(total)
    headline_width = len(headline) * FONT["advance"] * 60 / FONT["unitsPerEm"]
    used = sorted({c for c in headline + label + f"{active} active days" + "contributions in the last year"
                   + "JanFebMarAprMayJunJulAugSepOctNovDec" if c != " "})
    defs = "".join(f'<path id="g{ord(c)}" d="{FONT["glyphs"][c]}"/>' for c in used)
    summary = (f"{headline} contributions in the last year, on {active} active days. "
               f"The busiest week had {peak}.")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" width="{WIDTH}" height="{HEIGHT}" role="img" aria-labelledby="t d">
<title id="t">GitHub contributions per week</title>
<desc id="d">{summary}</desc>
<defs>{defs}</defs>
<rect x="1" y="1" width="{WIDTH - 2}" height="{HEIGHT - 2}" rx="14" fill="{color['bg']}" stroke="{color['line']}" stroke-width="2"/>
{text(headline, 60, LEFT, 84, color['ink'])}
{text("contributions in the last year", 28, LEFT + headline_width + 22, 84, color['mute'])}
{text(f"{active} active days", 28, RIGHT, 84, color['mute'], "end")}
{text(label, 26, label_x, TOP - 14, color['ink'], "end")}
<path fill="{color['bar']}" d="{bars}"/>
<path stroke="{color['line']}" stroke-width="2" d="M{LEFT} {BASE + 1}H{RIGHT}"/>
{months}
</svg>
"""


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "--data":
        data = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
        total, days = data["total"], data["days"]
    elif len(sys.argv) == 2:
        total, days = fetch(sys.argv[1])
    else:
        sys.exit(__doc__)
    if not total or len(days) < WEEKS * 7:
        sys.exit("No contribution data came back; keeping the current chart.")
    for theme in THEMES:
        path = ROOT / "assets" / f"activity-{theme}.svg"
        path.write_text(draw(total, days, theme), encoding="utf-8")
    print(f"{total:,} contributions drawn")


if __name__ == "__main__":
    main()
