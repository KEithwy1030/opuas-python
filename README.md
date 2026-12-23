# opuas-python

Lightweight, zero-dependency Python SDK for the **OpuAs Quantitative Football Data API** (`https://opuas.kaimoweb.cloud/go/github_python`).

## Quickstart (No API Key Required for Public Sample)

```python
from opuas import OpuAsClient

client = OpuAsClient()
print(client.health())
sample = client.sample()
print(sample["match"].keys())
```

## Authenticated Endpoints (7-Day Free Trial Key)

Request a free 7-day read-only API key (`1,000 req/day`) at https://opuas.kaimoweb.cloud/go/github_python.

```python
from opuas import OpuAsClient

client = OpuAsClient(api_key="opuas_trial_...")
feed = client.live_feed(status="live", limit=10)
probs = client.probabilities(feed["matches"][0]["match_id"])
emap = client.entity_map(entity_type="teams", query="Arsenal")
```

Questions or a larger quota: **hannah@kaimoweb.cloud**

## Data guides & comparisons

- [Football Data API overview](https://opuas.kaimoweb.cloud/football-data-api?utm_source=github_python) — coverage, pricing (Free 1,000/day, no card), endpoints
- [Live Win Probability API](https://opuas.kaimoweb.cloud/live-win-probability-api?utm_source=github_python) — minute-by-minute home/draw/away curve, backtestable history
- [xG API](https://opuas.kaimoweb.cloud/xg-api?utm_source=github_python) — every shot with xG, xGOT and coordinates
- [Pass Network API](https://opuas.kaimoweb.cloud/pass-network-api?utm_source=github_python) — player nodes + weighted pass edges per match
- [Historical football data buyout](https://opuas.kaimoweb.cloud/historical-football-data?utm_source=github_python) — one-time 2018-2026 archive (SQLite/Parquet), no subscription
- [Football data API for AI agents](https://opuas.kaimoweb.cloud/guides/football-data-api-for-ai-agents?utm_source=github_python) — MCP + REST setup
- [Honest comparisons](https://opuas.kaimoweb.cloud/compare/?utm_source=github_python) — including where other APIs are broader or cheaper
