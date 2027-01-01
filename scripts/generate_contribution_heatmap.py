import json
from pathlib import Path
from datetime import date

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "contributions.json"
OUT = ROOT / "assets" / "contribution-heatmap.svg"
PALETTE = ["#21262d", "#49363b", "#76505b", "#a87580", "#e0b9ad"]

payload = json.loads(DATA.read_text(encoding="utf-8"))
weeks = payload.get("weeks", [])
cell, gap, left, top = 11, 3, 24, 52
cols = max(1, len(weeks))
width = max(900, left * 2 + cols * (cell + gap))
height = 164
parts = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
    '<rect width="100%" height="100%" rx="10" fill="#161b22" stroke="#30363d"/>',
    '<g font-family="Verdana,Arial,sans-serif">',
    f'<text x="{left}" y="29" font-size="13" font-weight="700" fill="#c9a0a0">CONTRIBUTIONS</text>',
    f'<text x="{width-left}" y="29" text-anchor="end" font-size="11" fill="#8b949e">{payload.get("total", 0)} IN THE LAST YEAR</text>',
]
for x, week in enumerate(weeks):
    for day in week.get("contributionDays", []):
        count = int(day.get("contributionCount", 0))
        level = 0 if count == 0 else min(4, 1 + (count - 1) // 3)
        try:
            weekday = date.fromisoformat(day.get("date", "")).weekday()
        except ValueError:
            weekday = 0
        y = top + weekday * (cell + gap)
        parts.append(f'<rect x="{left + x * (cell + gap)}" y="{y}" width="{cell}" height="{cell}" rx="2" fill="{PALETTE[level]}"/>')
parts.append('</g></svg>')
OUT.write_text(''.join(parts), encoding='utf-8')
print(f"Created {OUT}")
