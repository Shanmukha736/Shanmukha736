"""Generate self-hosted GitHub stats and language SVG cards."""
import os
from pathlib import Path
from collections import Counter
import requests

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
USERNAME = os.getenv("GITHUB_USERNAME", "Shanmukha736")
TOKEN = os.getenv("GH_TOKEN") or os.getenv("GITHUB_TOKEN")
HEADERS = {"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28"}
if TOKEN:
    HEADERS["Authorization"] = f"Bearer {TOKEN}"

BG = "#161b22"
BORDER = "#30363d"
TEXT = "#e6edf3"
MUTED = "#8b949e"
ACCENT = "#A99BCB"
SAND = "#C9BFAE"


def get(url):
    response = requests.get(url, headers=HEADERS, timeout=30)
    response.raise_for_status()
    return response.json()


user = get(f"https://api.github.com/users/{USERNAME}")
repos = []
for page in range(1, 11):
    batch = get(f"https://api.github.com/users/{USERNAME}/repos?type=owner&sort=updated&per_page=100&page={page}")
    repos.extend(batch)
    if len(batch) < 100:
        break

stars = sum(repo.get("stargazers_count", 0) for repo in repos)
forks = sum(repo.get("forks_count", 0) for repo in repos)
lang_totals = Counter()
for repo in repos:
    if repo.get("fork"):
        continue
    try:
        languages = get(repo["languages_url"])
        lang_totals.update(languages)
    except requests.RequestException:
        continue


def card(title, subtitle, metrics, filename):
    width, height = 495, 174
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
             f'<rect x="1" y="1" width="493" height="172" rx="10" fill="{BG}" stroke="{BORDER}"/>',
             f'<text x="22" y="34" fill="{ACCENT}" font-family="Verdana,Arial,sans-serif" font-size="16" font-weight="700">{title}</text>',
             f'<text x="22" y="55" fill="{MUTED}" font-family="Verdana,Arial,sans-serif" font-size="10">{subtitle}</text>']
    positions = [(24, 100), (190, 100), (356, 100)]
    for (label, value), (x, y) in zip(metrics, positions):
        parts.append(f'<text x="{x}" y="{y}" fill="{TEXT}" font-family="Verdana,Arial,sans-serif" font-size="24" font-weight="700">{value}</text>')
        parts.append(f'<text x="{x}" y="{y+22}" fill="{MUTED}" font-family="Verdana,Arial,sans-serif" font-size="11">{label}</text>')
    parts.append(f'<rect x="22" y="145" width="451" height="3" rx="1.5" fill="{BORDER}"/><rect x="22" y="145" width="150" height="3" rx="1.5" fill="{ACCENT}"/>')
    parts.append('</svg>')
    (ASSETS / filename).write_text(''.join(parts), encoding='utf-8')

card("GitHub overview", f"PUBLIC ACTIVITY  /  @{USERNAME}", [
    ("PUBLIC REPOS", user.get("public_repos", 0)),
    ("STARS EARNED", stars),
    ("FORKS", forks),
], "github-stats.svg")

items = lang_totals.most_common(5)
total = sum(value for _, value in items) or 1
colors = [ACCENT, SAND, "#7F9DB5", "#A99BCB", "#86A99A"]
bar_x, bar_y, bar_w, bar_h = 22, 83, 451, 10
parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="495" height="174" viewBox="0 0 495 174">',
         f'<rect x="1" y="1" width="493" height="172" rx="10" fill="{BG}" stroke="{BORDER}"/>',
         f'<text x="22" y="34" fill="{ACCENT}" font-family="Verdana,Arial,sans-serif" font-size="16" font-weight="700">Languages</text>',
         f'<text x="22" y="55" fill="{MUTED}" font-family="Verdana,Arial,sans-serif" font-size="10">BY CODE BYTES  /  ORIGINAL PUBLIC REPOSITORIES</text>',
         f'<rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="5" fill="{BORDER}"/>']
x = bar_x
if items:
    for i, (name, value) in enumerate(items):
        segment = bar_w * value / total
        parts.append(f'<rect x="{x:.1f}" y="{bar_y}" width="{max(1, segment):.1f}" height="{bar_h}" fill="{colors[i % len(colors)]}"/>')
        x += segment
    for i, (name, value) in enumerate(items):
        col = i % 3
        row = i // 3
        x = 22 + col * 155
        y = 119 + row * 24
        parts.append(f'<circle cx="{x+4}" cy="{y-4}" r="4" fill="{colors[i % len(colors)]}"/>')
        parts.append(f'<text x="{x+14}" y="{y}" fill="{TEXT}" font-family="Verdana,Arial,sans-serif" font-size="11">{name}</text>')
else:
    parts.append(f'<text x="22" y="119" fill="{MUTED}" font-family="Verdana,Arial,sans-serif" font-size="12">Language data will appear after the profile workflow runs.</text>')
parts.append('</svg>')
(ASSETS / "top-languages.svg").write_text(''.join(parts), encoding='utf-8')
print("Generated assets/github-stats.svg and assets/top-languages.svg")
