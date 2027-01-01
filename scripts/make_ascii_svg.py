from pathlib import Path
from PIL import Image
import html

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "assets" / "pixel-avatar.webp"
OUTPUT = ROOT / "assets" / "ascii-portrait.svg"
CHARS = " .:-=+*#%@"

image = Image.open(SOURCE).convert("L")
width = 72
height = max(1, round(image.height / image.width * width * 0.5))
image = image.resize((width, height), Image.Resampling.NEAREST)
lines = []
for y in range(height):
    line = "".join(CHARS[min(9, pixel * 10 // 256)] for pixel in [image.getpixel((x, y)) for x in range(width)])
    lines.append(line)

content = "\n".join(lines)
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="{height * 12 + 30}" viewBox="0 0 900 {height * 12 + 30}"><rect width="100%" height="100%" fill="#211B1B"/><text x="20" y="22" fill="#D8B8A8" font-family="monospace" font-size="10" xml:space="preserve">{html.escape(content)}</text></svg>'''
OUTPUT.write_text(svg, encoding="utf-8")
print(f"Created {OUTPUT}")
