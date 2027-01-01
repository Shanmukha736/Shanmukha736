import json
from pathlib import Path
from datetime import date

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "contributions.json"
OUT = ROOT / "assets" / "contribution-heatmap.svg"
PALETTE = ["#21262D", "#34445A", "#526A82", "#718D9E", "#86A99A"]
BG, BORDER, TEXT, MUTED, ACCENT = "#161B22", "#30363D", "#E6EDF3", "#8B949E", "#A99BCB"
payload = json.loads(DATA.read_text(encoding="utf-8"))
weeks = payload.get("weeks", [])
width, height = 1000, 164
parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
 f'<rect width="{width}" height="{height}" rx="10" fill="{BG}" stroke="{BORDER}"/>',
 '<g font-family="Verdana,Arial,sans-serif">',
 f'<text x="24" y="29" font-size="13" font-weight="700" fill="{ACCENT}">CONTRIBUTIONS</text>',
 f'<text x="976" y="29" text-anchor="end" font-size="11" fill="{MUTED}">{payload.get("total", 0)} IN THE LAST YEAR</text>']
if weeks:
    cell, gap, left, top = 11, 3, 24, 52
    for x, week in enumerate(weeks[-66:]):
        for day in week.get("contributionDays", []):
            count = int(day.get("contributionCount", 0))
            level = 0 if count == 0 else min(4, 1 + (count - 1) // 3)
            try: weekday = date.fromisoformat(day.get("date", "")).weekday()
            except ValueError: weekday = 0
            parts.append(f'<rect x="{left + x * (cell + gap)}" y="{top + weekday * (cell + gap)}" width="{cell}" height="{cell}" rx="2" fill="{PALETTE[level]}"/>')
else:
    # Neutral placeholder cells communicate the layout without fabricating activity.
    for x in range(52):
        for y in range(7):
            parts.append(f'<rect x="{24 + x * 14}" y="{52 + y * 14}" width="11" height="11" rx="2" fill="{PALETTE[0]}"/>')
    parts.append(f'<text x="976" y="151" text-anchor="end" font-size="10" fill="{MUTED}">RUN THE PROFILE WORKFLOW TO LOAD LIVE CONTRIBUTIONS</text>')
parts.append('</g></svg>')
OUT.write_text(''.join(parts), encoding='utf-8')
print(f"Created {OUT}")
