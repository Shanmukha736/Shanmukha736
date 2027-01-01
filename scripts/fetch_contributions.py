import json
import os
from pathlib import Path
import requests

ROOT = Path(__file__).resolve().parents[1]
USERNAME = os.getenv("GITHUB_USERNAME", "Shanmukha736")
TOKEN = os.getenv("GH_TOKEN") or os.getenv("GITHUB_TOKEN")
OUT = ROOT / "data" / "contributions.json"

if not TOKEN:
    raise SystemExit("Set GH_TOKEN (recommended) or GITHUB_TOKEN before running this script.")

query = '''query($login: String!) { user(login: $login) { contributionsCollection { contributionCalendar { totalContributions weeks { contributionDays { date contributionCount color } } } } } }'''
response = requests.post(
    "https://api.github.com/graphql",
    headers={"Authorization": f"Bearer {TOKEN}"},
    json={"query": query, "variables": {"login": USERNAME}},
    timeout=30,
)
response.raise_for_status()
payload = response.json()
if payload.get("errors"):
    raise SystemExit("GitHub GraphQL error: " + "; ".join(e.get("message", "Unknown error") for e in payload["errors"]))
calendar = payload["data"]["user"]["contributionsCollection"]["contributionCalendar"]
data = {"username": USERNAME, "total": calendar["totalContributions"], "weeks": calendar["weeks"]}
OUT.write_text(json.dumps(data, indent=2), encoding="utf-8")
print(f"Saved {data['total']} contributions to {OUT}")
