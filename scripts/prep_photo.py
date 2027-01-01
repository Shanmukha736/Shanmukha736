from pathlib import Path
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parents[1]
source = ROOT / "assets" / "pixel-avatar.webp"
output = ROOT / "assets" / "pixel-avatar-preview.png"

if not source.exists():
    raise SystemExit(f"Avatar not found: {source}")

image = Image.open(source).convert("RGB")
image = ImageOps.fit(image, (512, 512), method=Image.Resampling.NEAREST)
image.save(output, optimize=True)
print(f"Created {output}")
