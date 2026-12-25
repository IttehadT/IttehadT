"""Refresh the GitHub profile from the public data available to GitHub Actions."""
from datetime import date, datetime, timedelta, timezone
from html import escape, unescape
import json
import os
import re
from pathlib import Path
import time
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[2]
START = "<!-- profile-stats:start -->"
END = "<!-- profile-stats:end -->"
PROFILE = """
query Profile($cursor: String) {
  user(login: "IttehadT") {
    createdAt
    repositories(first: 100, after: $cursor, privacy: PUBLIC, ownerAffiliations: [OWNER]) {
      totalCount
      pageInfo { hasNextPage endCursor }
      nodes {
        isFork
        languages(first: 100) { nodes { name } pageInfo { hasNextPage } }
      }
    }
  }
  search(type: ISSUE, first: 1, query: "author:IttehadT is:pr is:public") { issueCount }
}
"""
CALENDAR = """
query Calendar($from: DateTime!, $to: DateTime!) {
  user(login: "IttehadT") {
    contributionsCollection(from: $from, to: $to) {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}
"""


def graphql(query, **variables):
    request = Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": variables}).encode(),
        headers={"Authorization": "Bearer " + os.environ["GITHUB_TOKEN"],
                 "Content-Type": "application/json", "User-Agent": "IttehadT-profile"},
    )
    for attempt in range(3):
        try:
            with urlopen(request, timeout=25) as response:
                result = json.load(response)
            if result.get("errors") or not result.get("data"):
                raise ValueError("GitHub returned incomplete data")
            return result["data"]
        except (OSError, ValueError):
            if attempt == 2:
                raise
            time.sleep(3 * (attempt + 1))


def count(number):
    if type(number) is not int or number < 0:
        raise ValueError("Invalid GitHub count")
    return number


def collect(today, fetch=graphql):
    data = fetch(PROFILE, cursor=None)
    prs = count(data["search"]["issueCount"])
    user = data["user"]
    repos = count(user["repositories"]["totalCount"])
    first_year = date.fromisoformat(user["createdAt"][:10]).year
    languages = set()
    seen = 0
    cursors = set()
    while True:
        page = user["repositories"]
        for node in page["nodes"]:
            seen += 1
            if node["isFork"]:
                continue
            detected = node["languages"]
            if detected["pageInfo"]["hasNextPage"]:
                raise ValueError("Incomplete language list")
            languages.update(item["name"] for item in detected["nodes"])
        info = page["pageInfo"]
        if not info["hasNextPage"]:
            break
        cursor = info["endCursor"]
        if not cursor or cursor in cursors:
            raise ValueError("Invalid repository page")
        cursors.add(cursor)
        user = fetch(PROFILE, cursor=cursor)["user"]
    if not repos or seen != repos:
        raise ValueError("Incomplete repository list")

    # GitHub limits each calendar query to a year. Keep the streak across boundaries.
    start = date(first_year, 1, 1)
    total = longest = streak = 0
    previous = None
    while start <= today:
        end = min(start + timedelta(days=364), today)
        period = {"from": f"{start}T00:00:00Z", "to": f"{end}T23:59:59Z"}
        result = fetch(CALENDAR, **period)
        calendar = result["user"]["contributionsCollection"]["contributionCalendar"]
        days = {}
        for week in calendar["weeks"]:
            for entry in week["contributionDays"]:
                day = date.fromisoformat(entry["date"])
                if start <= day <= end:
                    days[day] = count(entry["contributionCount"])
        if not days or sum(days.values()) != count(calendar["totalContributions"]):
            raise ValueError("Incomplete contribution calendar")
        for day, contributions in sorted(days.items()):
            total += contributions
            if contributions:
                streak = streak + 1 if previous and (day - previous).days == 1 else 1
                longest = max(longest, streak)
                previous = day
        start = end + timedelta(days=1)
    if not total:
        raise ValueError("Empty contribution history")
    return total, longest, repos, prs, languages


def card(numbers, alt, mobile, dark):
    width, height = (690, 176) if mobile else (1120, 121)
    bg, border, ink, dim, red = (
        ("#141820", "#383b45", "#f0f3f9", "#c0c7d4", "#ff6479") if dark else
        ("#f9fafc", "#d6dce3", "#151921", "#525a66", "#ba1031")
    )
    y = 104 if mobile else 58
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-label="{alt}" font-family="Arial, Helvetica, sans-serif">',
        f'<title>{alt}</title>',
        f'<rect x="0.7" y="0.7" width="{width-1.4}" height="{height-1.4}" rx="14" '
        f'fill="{bg}" stroke="{border}" stroke-width="1.3"/>',
        f'<text x="{27 if mobile else 35}" y="{40 if mobile else 53}" fill="{red}" '
        'font-weight="700" letter-spacing="1.7" font-size="18">GITHUB STATS</text>',
        f'<text x="{662 if mobile else 35}" y="{40 if mobile else 82}" fill="{dim}" '
        f'text-anchor="{"end" if mobile else "start"}" font-size="18">All time</text>',
    ]
    labels = ("Contributions", "Longest streak", "Public repos", "Public PRs")
    for i, (value, label) in enumerate(zip(numbers, labels)):
        x = 93 + 169*i if mobile else 326 + 224*i
        if i or not mobile:
            left = x - (84 if mobile else 112)
            svg.append(f'<path d="M{left} {y-30}v60" stroke="{border}" stroke-width="1.3"/>')
        size = min(36 if mobile else 38, (250 if mobile else 320) // len(value))
        svg.append(f'<text x="{x}" y="{y}" text-anchor="middle" fill="{ink}" '
                   f'font-weight="700" font-size="{size}" letter-spacing="-1">{value}</text>')
        svg.append(f'<text x="{x}" y="{y+32}" text-anchor="middle" fill="{dim}" '
                   f'font-size="20" letter-spacing="-.35">{label}</text>')
    return "\n".join(svg + ["</svg>", ""])


def render(stats, root=ROOT):
    contributions, longest, repos, prs, languages = stats
    numbers = (f"{contributions:,}", f"{longest:,} day" + ("s" if longest != 1 else ""),
               f"{repos:,}", f"{prs:,}")
    alt = (f"GitHub stats · {numbers[0]} contributions · {longest:,}-day longest streak · "
           f"{numbers[2]} public repositories · {numbers[3]} public pull requests")
    files = {}
    for mobile in (False, True):
        for dark in (False, True):
            variant = ("mobile-" if mobile else "") + ("dark" if dark else "light")
            path = root / "assets" / f"activity-{variant}.svg"
            files[path] = card(numbers, alt, mobile, dark)
    picture = [
        '<a href="https://github.com/IttehadT?tab=overview"><picture>',
        '<source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="./assets/activity-mobile-dark.svg">',
        '<source media="(max-width: 640px)" srcset="./assets/activity-mobile-light.svg">',
        '<source media="(prefers-color-scheme: dark)" srcset="./assets/activity-dark.svg">',
        f'<img width="100%" alt="{alt}" src="./assets/activity-light.svg"></picture></a>',
    ]
    # A line break before a source tag would close the picture in GitHub Markdown.
    block = ["".join(picture)]
    readme = root / "README.md"
    original = readme.read_text(encoding="utf-8")
    if original.count(START) != 1 or original.count(END) != 1 or original.index(START) >= original.index(END):
        raise ValueError("Expected exactly one profile stats section")
    prefix, _, rest = original.partition(START)
    previous, _, suffix = rest.partition(END)

    # Keep a cumulative list of languages used across projects. The built-in
    # workflow token cannot inspect other private repositories. Retain their
    # aggregated names from the source scan and add public discoveries daily.
    known = {unescape(name) for name in re.findall(r"<code>([^<]+)</code>", previous)}
    names = sorted(known.union(languages), key=str.casefold)
    if names:
        tags = " ".join(f"<code>{escape(name)}</code>" for name in names)
        block.extend(["", f"**Languages across projects** · {len(names)}", "", tags])

    files[readme] = prefix + START + "\n" + "\n".join(block) + "\n" + END + suffix
    return files


def update(root=ROOT, fetch=graphql):
    # Nothing is written until all requests and validation succeed.
    files = render(collect(datetime.now(timezone.utc).date(), fetch), root)
    for path, content in files.items():
        if not path.exists() or path.read_text(encoding="utf-8") != content:
            path.write_text(content, encoding="utf-8")


if __name__ == "__main__":
    update()
