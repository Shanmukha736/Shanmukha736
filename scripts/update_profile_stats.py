
"""Generate self-hosted GitHub stats and language SVG cards."""

import os
from pathlib import Path
from collections import Counter
from xml.sax.saxutils import escape

import requests

# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)

USERNAME = os.getenv("GITHUB_USERNAME", "Shanmukha736")
TOKEN = os.getenv("GH_TOKEN") or os.getenv("GITHUB_TOKEN")

HEADERS = {
    "Accept": "application/vnd.github+json",
    "X-GitHub-Api-Version": "2022-11-28",
}

if TOKEN:
    HEADERS["Authorization"] = f"Bearer {TOKEN}"

BG = "#161b22"
BORDER = "#30363d"
TEXT = "#e6edf3"
MUTED = "#8b949e"
ACCENT = "#A99BCB"
SAND = "#C9BFAE"

COLORS = [
    ACCENT,
    SAND,
    "#7F9DB5",
    "#A99BCB",
    "#86A99A",
]

SESSION = requests.Session()
SESSION.headers.update(HEADERS)


# --------------------------------------------------
# GITHUB API
# --------------------------------------------------

def get(url):
    """Fetch JSON data from GitHub API."""
    response = SESSION.get(url, timeout=30)
    response.raise_for_status()
    return response.json()


def fetch_repositories():
    """Fetch all public repositories owned by the user."""
    repositories = []
    page = 1

    while True:
        url = (
            f"https://api.github.com/users/{USERNAME}/repos"
            f"?type=owner&sort=updated&per_page=100&page={page}"
        )

        batch = get(url)
        repositories.extend(batch)

        if len(batch) < 100:
            break

        page += 1

    return repositories


# --------------------------------------------------
# FETCH PROFILE DATA
# --------------------------------------------------

def collect_statistics():
    """Collect repository, star, fork and language statistics."""

    user = get(f"https://api.github.com/users/{USERNAME}")
    repositories = fetch_repositories()

    stars = sum(
        repo.get("stargazers_count", 0)
        for repo in repositories
    )

    forks = sum(
        repo.get("forks_count", 0)
        for repo in repositories
    )

    language_totals = Counter()

    for repo in repositories:

        # Exclude forked repositories from language statistics.
        if repo.get("fork"):
            continue

        try:
            languages = get(repo["languages_url"])
            language_totals.update(languages)

        except requests.RequestException as error:
            print(
                f"Could not fetch languages for "
                f"{repo.get('name')}: {error}"
            )

    return user, stars, forks, language_totals


# --------------------------------------------------
# GITHUB OVERVIEW CARD
# --------------------------------------------------

def generate_stats_card(user, stars, forks):

    width = 495
    height = 174

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" '
        f'width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}">',

        f'<rect x="1" y="1" width="493" height="172" '
        f'rx="10" fill="{BG}" stroke="{BORDER}"/>',

        f'<text x="22" y="34" fill="{ACCENT}" '
        f'font-family="Verdana,Arial,sans-serif" '
        f'font-size="16" font-weight="700">'
        f'GitHub overview</text>',

        f'<text x="22" y="55" fill="{MUTED}" '
        f'font-family="Verdana,Arial,sans-serif" '
        f'font-size="10">'
        f'PUBLIC ACTIVITY  /  @{escape(USERNAME)}</text>',
    ]

    metrics = [
        ("PUBLIC REPOS", user.get("public_repos", 0)),
        ("STARS EARNED", stars),
        ("FORKS", forks),
    ]

    positions = [
        (24, 100),
        (190, 100),
        (356, 100),
    ]

    for (label, value), (x, y) in zip(metrics, positions):

        parts.append(
            f'<text x="{x}" y="{y}" fill="{TEXT}" '
            f'font-family="Verdana,Arial,sans-serif" '
            f'font-size="24" font-weight="700">'
            f'{value}</text>'
        )

        parts.append(
            f'<text x="{x}" y="{y + 22}" fill="{MUTED}" '
            f'font-family="Verdana,Arial,sans-serif" '
            f'font-size="11">{label}</text>'
        )

    parts.append(
        f'<rect x="22" y="145" width="451" height="3" '
        f'rx="1.5" fill="{BORDER}"/>'
    )

    parts.append(
        f'<rect x="22" y="145" width="150" height="3" '
        f'rx="1.5" fill="{ACCENT}"/>'
    )

    parts.append("</svg>")

    output = ASSETS / "github-stats.svg"
    output.write_text("".join(parts), encoding="utf-8")

    print(f"Generated {output}")


# --------------------------------------------------
# TOP LANGUAGES CARD
# --------------------------------------------------

def generate_languages_card(language_totals):

    width = 495
    height = 174

    # Five most-used languages.
    items = language_totals.most_common(5)

    # Use all language bytes as the percentage denominator.
    total = sum(language_totals.values())

    bar_x = 22
    bar_y = 83
    bar_w = 451
    bar_h = 10

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" '
        f'width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}">',

        f'<rect x="1" y="1" width="493" height="172" '
        f'rx="10" fill="{BG}" stroke="{BORDER}"/>',

        f'<text x="22" y="34" fill="{ACCENT}" '
        f'font-family="Verdana,Arial,sans-serif" '
        f'font-size="16" font-weight="700">'
        f'Languages</text>',

        f'<text x="22" y="55" fill="{MUTED}" '
        f'font-family="Verdana,Arial,sans-serif" '
        f'font-size="10">'
        f'BY CODE BYTES  /  ORIGINAL PUBLIC REPOSITORIES'
        f'</text>',

        f'<rect x="{bar_x}" y="{bar_y}" '
        f'width="{bar_w}" height="{bar_h}" '
        f'rx="5" fill="{BORDER}"/>',
    ]

    if items and total > 0:

        current_x = bar_x

        for index, (name, value) in enumerate(items):

            segment_width = bar_w * value / total

            parts.append(
                f'<rect x="{current_x:.2f}" '
                f'y="{bar_y}" '
                f'width="{segment_width:.2f}" '
                f'height="{bar_h}" '
                f'fill="{COLORS[index % len(COLORS)]}"/>'
            )

            current_x += segment_width

        # Language labels.
        for index, (name, value) in enumerate(items):

            col = index % 3
            row = index // 3

            x = 22 + col * 155
            y = 119 + row * 24

            percentage = (value / total) * 100

            parts.append(
                f'<circle cx="{x + 4}" cy="{y - 4}" '
                f'r="4" fill="{COLORS[index % len(COLORS)]}"/>'
            )

            parts.append(
                f'<text x="{x + 14}" y="{y}" '
                f'fill="{TEXT}" '
                f'font-family="Verdana,Arial,sans-serif" '
                f'font-size="11">'
                f'{escape(name)} ({percentage:.1f}%)'
                f'</text>'
            )

    else:

        parts.append(
            f'<text x="22" y="119" fill="{MUTED}" '
            f'font-family="Verdana,Arial,sans-serif" '
            f'font-size="12">'
            f'Language data will appear after the profile workflow runs.'
            f'</text>'
        )

    parts.append("</svg>")

    output = ASSETS / "top-languages.svg"
    output.write_text("".join(parts), encoding="utf-8")

    print(f"Generated {output}")


# --------------------------------------------------
# MAIN
# --------------------------------------------------

def main():

    print(f"Updating GitHub profile for @{USERNAME}...")

    user, stars, forks, language_totals = collect_statistics()

    generate_stats_card(user, stars, forks)
    generate_languages_card(language_totals)

    print("GitHub profile statistics updated successfully!")


if __name__ == "__main__":
    main()
