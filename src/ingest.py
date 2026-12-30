import json, requests
from pathlib import Path

host = ".".join(["api", "coingecko", "com"])
path = "/".join(["api", "v3", "coins", "markets"])
url = f"https://{host}/{path}"

params = {"vs_currency": "usd", "order": "market_cap_desc", "per_page": 20, "page": 1}

response = requests.get(url, params=params, timeout=15)
response.raise_for_status()
data = response.json()

out_file = Path("data/raw/markets.json")
out_file.write_text(json.dumps(data, indent=2), encoding="utf-8")
print(f"DONE! Saved {len(data)} coins to {out_file}")
