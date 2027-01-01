from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "terminal-card.svg"
OUT.write_text('''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="220" viewBox="0 0 640 220"><rect width="640" height="220" rx="10" fill="#211B1B" stroke="#76534F" stroke-width="3"/><rect width="640" height="36" rx="10" fill="#76534F"/><g fill="#2B2222"><circle cx="22" cy="18" r="5"/><circle cx="42" cy="18" r="5"/><circle cx="62" cy="18" r="5"/></g><g font-family="monospace" font-size="16" fill="#E8DDD4"><text x="26" y="78">$ whoami</text><text x="26" y="112" fill="#D8B8A8">shanmukha / developer</text><text x="26" y="150">$ focus --now</text><text x="26" y="184" fill="#C4A99E">DSA · Java · Backend Development</text></g></svg>''', encoding="utf-8")
print(f"Created {OUT}")
