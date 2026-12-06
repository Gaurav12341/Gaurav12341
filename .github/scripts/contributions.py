"""Render the public GitHub contribution calendar as an animated SVG card.

Reads https://github.com/users/<user>/contributions (public, no token needed) and writes
assets/contributions.svg in the same visual system as the other profile cards.

usage: python .github/scripts/contributions.py <github-user> <output.svg>
"""
import datetime as dt
import html
import re
import sys
import urllib.request

USER = sys.argv[1] if len(sys.argv) > 1 else "Gaurav12341"
OUT = sys.argv[2] if len(sys.argv) > 2 else "assets/contributions.svg"

req = urllib.request.Request(
    f"https://github.com/users/{USER}/contributions",
    headers={"User-Agent": "profile-readme-contributions"},
)
page = urllib.request.urlopen(req, timeout=30).read().decode("utf-8")

days = {}
for td in re.findall(r"<td[^>]*ContributionCalendar-day[^>]*>", page):
    d = re.search(r'data-date="(\d{4}-\d{2}-\d{2})"', td)
    lv = re.search(r'data-level="(\d)"', td)
    if d and lv:
        days[dt.date.fromisoformat(d.group(1))] = int(lv.group(1))
if not days:
    sys.exit("no contribution data found; GitHub may have changed the page format")

m = re.search(r"([\d,]+)\s+contributions?\s+in the last year", re.sub(r"\s+", " ", page))
total = m.group(1) if m else None

# grid: columns are weeks starting Sunday, like GitHub
start = min(days)
start -= dt.timedelta(days=(start.weekday() + 1) % 7)
end = max(days)
weeks = (end - start).days // 7 + 1

# streaks (any activity counts)
active = sorted(d for d, lv in days.items() if lv > 0)
longest = run = 0
prev = None
for d in active:
    run = run + 1 if prev and (d - prev).days == 1 else 1
    longest = max(longest, run)
    prev = d
current = 0
d = end if days.get(end, 0) > 0 else end - dt.timedelta(days=1)
while days.get(d, 0) > 0:
    current += 1
    d -= dt.timedelta(days=1)
active_days = len(active)

W, H = 1280, 330
CELL, GAP = 14, 4
STEP = CELL + GAP
gx = (W - weeks * STEP + GAP) // 2
gy = 132
SWEEP = 7.0  # seconds per pass
FILL = ["#141821", "#1B3B33", "#1F6B55", "#26A07C", "#2DD4A3"]

cells, flashes, months = [], [], []
last_month = None
for w in range(weeks):
    for wd in range(7):
        day = start + dt.timedelta(days=w * 7 + wd)
        if day not in days:
            continue
        x, y = gx + w * STEP, gy + wd * STEP
        lv = days[day]
        cells.append(f'<rect x="{x}" y="{y}" width="{CELL}" height="{CELL}" rx="3.5" fill="{FILL[lv]}"/>')
        if lv > 0:
            delay = SWEEP * (w + 0.5) / weeks
            flashes.append(
                f'<rect class="f" style="animation-delay:{delay:.2f}s" x="{x - 2}" y="{y - 2}" '
                f'width="{CELL + 4}" height="{CELL + 4}" rx="5"/>'
            )
    first = start + dt.timedelta(days=w * 7)
    if first.month != last_month and w < weeks - 2:
        if last_month is not None or first.day <= 7:
            months.append(f'<text x="{gx + w * STEP}" y="{gy - 12}">{first.strftime("%b")}</text>')
        last_month = first.month

span = weeks * STEP - GAP
headline = f"{total} contributions" if total else f"{active_days} active days"
stats = [
    ("ACTIVE DAYS", str(active_days)),
    ("LONGEST STREAK", f"{longest} d"),
    ("CURRENT STREAK", f"{current} d"),
]
stat_svg = []
sx = gx + span
for label, value in reversed(stats):
    stat_svg.append(
        f'<text x="{sx}" y="70" text-anchor="end" class="mono" font-size="12" letter-spacing="2" fill="#7D8396">{label}</text>'
        f'<text x="{sx}" y="98" text-anchor="end" class="sans" font-size="24" font-weight="600" fill="#ECEEF3">{value}</text>'
    )
    sx -= 190

legend_x = gx + span - 5 * STEP - 44
legend = "".join(
    f'<rect x="{legend_x + 40 + i * STEP}" y="{gy + 7 * STEP + 14}" width="{CELL}" height="{CELL}" rx="3.5" fill="{c}"/>'
    for i, c in enumerate(FILL)
)

svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t">
  <title id="t">{html.escape(headline)} in the last year. Longest streak {longest} days.</title>
  <defs>
    <radialGradient id="gE" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#2DD4A3" stop-opacity=".14"/><stop offset="1" stop-color="#2DD4A3" stop-opacity="0"/></radialGradient>
    <linearGradient id="beam" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#2DD4A3" stop-opacity="0"/>
      <stop offset=".7" stop-color="#2DD4A3" stop-opacity=".16"/>
      <stop offset="1" stop-color="#9BEFD3" stop-opacity=".55"/>
    </linearGradient>
    <clipPath id="card"><rect width="{W}" height="{H}" rx="28"/></clipPath>
    <clipPath id="grid"><rect x="{gx - 4}" y="{gy - 4}" width="{span + 8}" height="{7 * STEP + 4}"/></clipPath>
  </defs>
  <style>
    .sans {{ font-family: ui-sans-serif, -apple-system, BlinkMacSystemFont, "Segoe UI Variable Display", "Segoe UI", system-ui, sans-serif; }}
    .mono {{ font-family: ui-monospace, "SF Mono", "Cascadia Code", "JetBrains Mono", Consolas, monospace; }}
    /* a scan beam sweeps the year; active days flare as it passes (constant motion = linear) */
    .beam {{ animation: sweep {SWEEP}s linear infinite; }}
    @keyframes sweep {{ from {{ transform: translateX(0); }} to {{ transform: translateX({span + 60}px); }} }}
    .f {{ fill: none; stroke: #9BEFD3; stroke-width: 1.5; opacity: 0; animation: flare {SWEEP}s linear infinite; }}
    @keyframes flare {{ 0% {{ opacity: .9; }} 9% {{ opacity: 0; }} 100% {{ opacity: 0; }} }}
    @media (prefers-reduced-motion: reduce) {{ .beam, .f {{ animation: none; }} .beam {{ opacity: 0; }} }}
  </style>
  <g clip-path="url(#card)">
    <rect width="{W}" height="{H}" fill="#07080C"/>
    <circle cx="{W - 140}" cy="20" r="320" fill="url(#gE)"/>
  </g>
  <rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="27.5" fill="none" stroke="#FFFFFF" stroke-opacity=".08"/>

  <text x="{gx}" y="62" class="mono" font-size="12.5" letter-spacing="2.6" fill="#7D8396">GITHUB · LAST 12 MONTHS</text>
  <text x="{gx - 2}" y="98" class="sans" font-size="30" font-weight="650" letter-spacing="-.6" fill="#F1F2F6">{html.escape(headline)}</text>
  {''.join(stat_svg)}

  <g class="mono" font-size="12" fill="#6F7689">{''.join(months)}</g>
  <g class="mono" font-size="11" fill="#5C6273" text-anchor="end">
    <text x="{gx - 10}" y="{gy + 1 * STEP + 11}">Mon</text>
    <text x="{gx - 10}" y="{gy + 3 * STEP + 11}">Wed</text>
    <text x="{gx - 10}" y="{gy + 5 * STEP + 11}">Fri</text>
  </g>
  {''.join(cells)}
  <g clip-path="url(#grid)"><rect class="beam" x="{gx - 60}" y="{gy - 4}" width="60" height="{7 * STEP + 4}" fill="url(#beam)"/></g>
  {''.join(flashes)}

  <g class="mono" font-size="11.5" fill="#6F7689">
    <text x="{legend_x}" y="{gy + 7 * STEP + 25}">less</text>
    {legend}
    <text x="{legend_x + 46 + 5 * STEP}" y="{gy + 7 * STEP + 25}">more</text>
  </g>
  <text x="{gx}" y="{gy + 7 * STEP + 25}" class="mono" font-size="11.5" fill="#5C6273">updated {dt.date.today():%d %b %Y} · public contributions</text>
</svg>
"""
with open(OUT, "w", encoding="utf-8") as fh:
    fh.write(svg)
print(f"wrote {OUT}: {weeks} weeks, {active_days} active days, total={total}")
