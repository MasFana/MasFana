#!/usr/bin/env python3
"""Draw the profile plates in assets/: hero.svg and stars.svg.

Data comes directly from GitHub REST API.
Run with GITHUB_TOKEN set, or rely on anonymous rate limit.
"""

from __future__ import annotations

import json
import os
import pathlib
import urllib.request
from datetime import date

USER = "MasFana"
ROWS = 8
ASSETS = pathlib.Path(__file__).resolve().parent.parent / "assets"
HERO_OUT = ASSETS / "hero.svg"
STARS_OUT = ASSETS / "stars.svg"

# GitHub linguist colors, so each bar matches the language bar on the repo page.
COLOR = {
    "TypeScript": "#3178C6",
    "Python": "#3572A5",
    "Jupyter Notebook": "#DA5B0B",
    "JavaScript": "#F1E05A",
    "HTML": "#E34C26",
    "PHP": "#4F5D95",
    "C#": "#178600",
    "Blade": "#F7523F",
    "Go": "#00ADD8",
    "Svelte": "#FF3E00",
    "Rust": "#DEA584",
    "Kotlin": "#A97BFF",
    "Dart": "#00B4AB",
    "Java": "#B07219",
    "CSS": "#563D7C",
    "C++": "#F34B7D",
    "Shell": "#89E051",
    "Makefile": "#427819",
    "Vue": "#41B883",
}
OTHER = "#A8A39A"

# Night printmaker palette aligned with masfana.github.io.
BG = "#101115"
SURFACE = "#18171C"
LINE = "#2A2C34"
INK = "#F4EFE7"
DIM = "#A8A39A"
SPOT = "#FF653B"
SPOT_INK = "#101115"

DISPLAY = "system-ui,-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"


def get(url: str) -> bytes:
    req = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": USER,
        },
    )
    token = os.environ.get("GITHUB_TOKEN")
    if token and "api.github.com" in url:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req) as res:
        return res.read()


def fetch_user() -> dict:
    return json.loads(get(f"https://api.github.com/users/{USER}"))


def fetch_repos() -> list[dict]:
    repos, page = [], 1
    while True:
        batch = json.loads(
            get(
                f"https://api.github.com/users/{USER}/repos"
                f"?per_page=100&page={page}&sort=pushed&type=owner"
            )
        )
        repos += batch
        if len(batch) < 100:
            return repos
        page += 1


def esc(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def lifted(hex_color: str) -> str:
    """Lighten a linguist color that would sink into the #101115 ink ground."""
    r, g, b = (int(hex_color[i : i + 2], 16) for i in (1, 3, 5))
    luminance = (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255
    if luminance >= 0.25:
        return hex_color
    r, g, b = (round(c + (255 - c) * 0.5) for c in (r, g, b))
    return f"#{r:02X}{g:02X}{b:02X}"


def draw_hero(user: dict, repos: list[dict]) -> str:
    own = [r for r in repos if not r["fork"] and not r["archived"]]
    stars = sum(r["stargazers_count"] for r in own)
    own_count = len(own)
    public_count = int(user.get("public_repos", len(repos)))
    followers = int(user.get("followers", 0))
    today = date.today().isoformat()

    width, height = 840, 240
    aria = (
        f"Editorial printmaker plate for MasFana: "
        f"{own_count} own repos, {public_count} public, {stars} stars, "
        f"{followers} followers."
    )

    ruler_rows = []
    for idx, y in enumerate((38, 78, 118, 158, 198), start=1):
        label = f"00{idx}"
        if idx == 5:
            ruler_rows.append(
                f'<rect x="8" y="{y - 14}" width="34" height="20" rx="2" fill="{SPOT}"/>'
                f'<text x="25" y="{y}" fill="{SPOT_INK}" font-size="11" '
                f'font-weight="700" font-family="{MONO}" text-anchor="middle">{label}</text>'
            )
        else:
            ruler_rows.append(
                f'<text x="25" y="{y}" fill="{DIM}" font-size="10.5" '
                f'font-family="{MONO}" text-anchor="middle">{label}</text>'
                f'<line x1="45" y1="{y - 3}" x2="52" y2="{y - 3}" stroke="{LINE}" stroke-width="1"/>'
            )

    counters = [
        (76, str(own_count), "OWN REPOS"),
        (232, str(public_count), "PUBLIC"),
        (370, str(stars), "STARS"),
        (498, str(followers), "FOLLOWERS"),
    ]
    counter_svg = []
    for i, (cx, num, label) in enumerate(counters):
        if i > 0:
            div_x = cx - 18
            counter_svg.append(
                f'<line x1="{div_x}" y1="158" x2="{div_x}" y2="184" '
                f'stroke="{LINE}" stroke-width="1"/>'
            )
        counter_svg.append(
            f'<text x="{cx}" y="177" font-family="{MONO}">'
            f'<tspan fill="{INK}" font-size="15" font-weight="700">{esc(num)}</tspan>'
            f'<tspan fill="{DIM}" font-size="10.5" dx="7">{esc(label)}</tspan>'
            f"</text>"
        )

    stack = (
        "Go · Rust · Kotlin · TypeScript · SvelteKit · "
        "Laravel · Python · C++ · Cloudflare"
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{esc(aria)}">
  <title>{esc(aria)}</title>
  <style>
    .plate-in{{animation:fadein .45s ease-out backwards}}
    .seal{{transform-box:fill-box;transform-origin:center;animation:stamp .55s cubic-bezier(.22,1,.36,1) .12s backwards}}
    @keyframes fadein{{from{{opacity:0}}}}
    @keyframes stamp{{from{{opacity:0;transform:scale(.92)}}to{{opacity:1;transform:scale(1)}}}}
    @media (prefers-reduced-motion:reduce){{.plate-in,.seal{{animation:none}}}}
  </style>
  <rect x="0.75" y="0.75" width="{width - 1.5}" height="{height - 1.5}" rx="8" fill="{BG}" stroke="{LINE}" stroke-width="1.5"/>
  <rect x="1.5" y="1.5" width="50.5" height="{height - 3}" rx="6" fill="{SURFACE}"/>
  <line x1="52" y1="1" x2="52" y2="{height - 1}" stroke="{LINE}" stroke-width="1"/>
  {"".join(ruler_rows)}
  <g class="plate-in">
    <text x="76" y="30" fill="{DIM}" font-size="10.5" font-family="{MONO}" letter-spacing="0.8">PLATE 005 // INDONESIA · GITHUB.COM/MASFANA</text>
    <text x="76" y="76" fill="{INK}" font-size="38" font-weight="900" font-family="{DISPLAY}" letter-spacing="-0.6">MASFANA</text>
    <text x="76" y="101" font-size="14" font-family="{MONO}">
      <tspan fill="{DIM}">@MasFana · </tspan><tspan fill="{SPOT}" font-weight="700">masfana.github.io</tspan>
    </text>
    <text x="76" y="129" fill="{INK}" font-size="14.5" font-family="{DISPLAY}">I run into a problem, then write the program that fixes it.</text>
    <line x1="76" y1="148" x2="816" y2="148" stroke="{LINE}" stroke-width="1"/>
    {"".join(counter_svg)}
    <text x="816" y="176" fill="{DIM}" font-size="10.5" font-family="{MONO}" text-anchor="end">SYNCED {today}</text>
    <line x1="76" y1="194" x2="816" y2="194" stroke="{LINE}" stroke-width="1"/>
    <text x="76" y="218" fill="{SPOT}" font-size="10.5" font-weight="700" font-family="{MONO}" letter-spacing="0.8">STACK</text>
    <text x="130" y="218" fill="{DIM}" font-size="12" font-family="{MONO}">{esc(stack)}</text>
  </g>
  <g class="seal">
    <rect x="742" y="39" width="70" height="70" rx="4" fill="{SPOT}"/>
    <rect x="736" y="33" width="70" height="70" rx="4" fill="{BG}" stroke="{INK}" stroke-width="2"/>
    <circle cx="771" cy="68" r="23" fill="none" stroke="{LINE}" stroke-width="1.2"/>
    <line x1="771" y1="40" x2="771" y2="48" stroke="{SPOT}" stroke-width="1.4"/>
    <line x1="771" y1="88" x2="771" y2="96" stroke="{SPOT}" stroke-width="1.4"/>
    <line x1="743" y1="68" x2="751" y2="68" stroke="{SPOT}" stroke-width="1.4"/>
    <line x1="791" y1="68" x2="799" y2="68" stroke="{SPOT}" stroke-width="1.4"/>
    <text x="771" y="80" fill="{SPOT}" font-size="34" font-weight="900" font-family="{DISPLAY}" text-anchor="middle">F</text>
  </g>
</svg>
'''


def draw_stars(repos: list[dict]) -> str:
    own = [r for r in repos if not r["fork"] and not r["archived"]]
    ranked = sorted(
        own, key=lambda r: (r["stargazers_count"], r["pushed_at"]), reverse=True
    )[:ROWS]
    stars = sum(r["stargazers_count"] for r in own)
    most = max((r["stargazers_count"] for r in ranked), default=1) or 1

    width, left, bar_x, bar_w, top, step = 680, 52, 260, 336, 96, 46
    height = top + step * len(ranked) + 40
    scale = bar_w / most

    def row(i: int, repo: dict) -> str:
        y, delay = top + step * i, i * 85
        name = (
            repo["name"] if len(repo["name"]) <= 21 else repo["name"][:20] + "\u2026"
        )
        language = repo["language"] or "no language"
        bar_color = SPOT if i == 0 else lifted(COLOR.get(repo["language"] or "", OTHER))
        index_color = SPOT if i == 0 else DIM
        index_label = f"{i + 1:02d}"
        index_mark = (
            f'<rect x="16" y="{y + 6}" width="3" height="26" fill="{SPOT}"/>'
            if i == 0
            else ""
        )
        return (
            f'<g><title>{esc(repo["name"])}: {repo["stargazers_count"]} stars, {esc(language)}</title>'
            f"{index_mark}"
            f'<text x="26" y="{y + 22}" fill="{index_color}" font-size="11.5" '
            f'font-weight="700">{index_label}</text>'
            f'<text x="{left}" y="{y + 18}" fill="{INK}" font-size="15.5" font-weight="600">{esc(name)}</text>'
            f'<text x="{left}" y="{y + 35}" fill="{DIM}" font-size="11.5">{esc(language)}</text>'
            f'<rect class="bar" style="animation-delay:{delay}ms" x="{bar_x}" y="{y + 8}" '
            f'width="{max(4, repo["stargazers_count"] * scale):.1f}" '
            f'height="20" rx="3" fill="{bar_color}"/>'
            f'<text class="num" style="animation-delay:{delay + 220}ms" x="{width - 24}" '
            f'y="{y + 23}" fill="{index_color if i == 0 else INK}" font-size="15.5" '
            f'font-weight="700" text-anchor="end">{repo["stargazers_count"]}</text></g>'
        )

    names = ", ".join(r["name"] for r in ranked[:3])
    aria = (
        f"Bar chart of the {len(ranked)} most starred repositories: {names} and five more, "
        f"from {most} stars down. {stars} stars across {len(own)} repositories I wrote."
    )
    style = (
        "\n  <style>"
        ".bar{transform-origin:left center;animation:grow .45s ease-out backwards}"
        ".num{animation:show .35s ease-out backwards}"
        "@keyframes grow{from{transform:scaleX(0)}}"
        "@keyframes show{from{opacity:0}}"
        "@media (prefers-reduced-motion:reduce){.bar,.num{animation:none}}"
        "</style>"
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{esc(aria)}">
  <title>{esc(aria)}</title>{style}
  <rect x="0.75" y="0.75" width="{width - 1.5}" height="{height - 1.5}" rx="8" fill="{BG}" stroke="{LINE}" stroke-width="1.5"/>
  <rect x="16" y="20" width="3" height="22" fill="{SPOT}"/>
  <text x="28" y="36" fill="{INK}" font-size="17" font-weight="700" font-family="{MONO}">the ones people starred</text>
  <text x="{width - 24}" y="36" fill="{DIM}" font-size="12.5" font-family="{MONO}" text-anchor="end">{len(own)} repos · {stars} stars</text>
  <line x1="24" y1="54" x2="{width - 24}" y2="54" stroke="{LINE}"/>
  <text x="24" y="76" fill="{DIM}" font-size="11.5" font-family="{MONO}">stars received, forks excluded · bar length is the number at its end</text>
  <g font-family="{MONO}">
  {"".join(row(i, r) for i, r in enumerate(ranked))}
  </g>
  <text x="24" y="{height - 14}" fill="{DIM}" font-size="11.5" font-family="{MONO}">counted {date.today().isoformat()} · redrawn every Monday by tools/plot.py</text>
</svg>
'''


if __name__ == "__main__":
    ASSETS.mkdir(parents=True, exist_ok=True)
    user = fetch_user()
    repos = fetch_repos()
    own = [r for r in repos if not r["fork"] and not r["archived"]]

    HERO_OUT.write_text(draw_hero(user, repos))
    STARS_OUT.write_text(draw_stars(repos))

    top = sorted(
        own, key=lambda r: (r["stargazers_count"], r["pushed_at"]), reverse=True
    )[:ROWS]
    print(f"{len(own)} own repos · {sum(r['stargazers_count'] for r in own)} stars")
    print("top:", ", ".join(f"{r['name']}={r['stargazers_count']}" for r in top))
    print(f"{HERO_OUT.name} {HERO_OUT.stat().st_size} bytes")
    print(f"{STARS_OUT.name} {STARS_OUT.stat().st_size} bytes")
