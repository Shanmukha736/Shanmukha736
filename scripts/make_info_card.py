from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "terminal-card.svg"
OUT.write_text('<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="190" viewBox="0 0 1000 190"><rect x="1.5" y="1.5" width="997" height="187" rx="9" fill="#161B22" stroke="#30363D" stroke-width="3"/><path d="M2 42H998" stroke="#30363D" stroke-width="2"/><g fill="#A99BCB"><circle cx="24" cy="22" r="5"/><circle cx="43" cy="22" r="5"/><circle cx="62" cy="22" r="5"/></g><g font-family="monospace" font-size="17"><text x="28" y="83" fill="#8B949E">$ whoami</text><text x="28" y="113" fill="#E6EDF3">shanmukh / software developer</text><text x="28" y="149" fill="#8B949E">$ focus --now</text><text x="28" y="174" fill="#86A99A">backend engineering  ·  artificial intelligence  ·  machine learning</text></g></svg>', encoding="utf-8")
print(f"Created {OUT}")
