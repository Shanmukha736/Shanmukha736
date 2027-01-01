from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "typing-banner.svg"
svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="210" viewBox="0 0 1000 210"><rect width="1000" height="210" rx="10" fill="#2B2222"/><rect x="14" y="14" width="972" height="182" rx="5" fill="none" stroke="#76534F" stroke-width="3"/><g fill="#D8B8A8" font-family="monospace"><text x="64" y="88" font-size="42" font-weight="bold">SHANMUKHA</text><text x="66" y="124" font-size="17">COMPUTER SCIENCE STUDENT / DEVELOPER</text><text x="66" y="158" font-size="13">Building software, one thoughtful step at a time.</text></g><rect x="66" y="172" width="10" height="10" fill="#D8B8A8"/></svg>'''
OUT.write_text(svg, encoding="utf-8")
print(f"Created {OUT}")
