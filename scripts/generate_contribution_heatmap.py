import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "contributions.json"
OUT = ROOT / "assets" / "contribution-heatmap.svg"
PALETTE = ["#332929", "#59403D", "#76534F", "#A77C70", "#D8B8A8"]

payload = json.loads(DATA.read_text(encoding="utf-8"))
weeks = payload.get("weeks", [])
cell, gap, left, top = 10, 3, 24, 44
cols = max(1, len(weeks))
width = max(900, left * 2 + cols * (cell + gap))
height = 150
parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">', '<rect width="100%" height="100%" rx="9" fill="#2B2222"/>', '<g font-family="monospace" fill="#D8B8A8">', f'<text x="{left}" y="25" font-size="14">CONTRIBUTIONS / {payload.get("total", 0)} IN THE LAST YEAR</text>', '</g>']
for x, week in enumerate(weeks):
    for day in week.get("contributionDays", []):
        date = day.get("date", "")
        count = int(day.get("contributionCount", 0))
        level = 0 if count == 0 else min(4, 1 + count // 3)
        try:
            weekday = __import__("datetime").date.fromisoformat(date).weekday()
        except ValueError:
            weekday = 0
        y = top + weekday * (cell + gap)
        parts.append(f'<rect x="{left + x * (cell + gap)}" y="{y}" width="{cell}" height="{cell}" rx="2" fill="{PALETTE[level]}"/>')
parts.append('</svg>')
OUT.write_text("".join(parts), encoding="utf-8")
print(f"Created {OUT}")
