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

## Authenticated Endpoints (Free API Key)

Get a free API key (**1,000 requests/day forever, no card**, last 30 days + live; optional 7-day evaluation trial at 5,000/day, last 90 days; paid plans from $29/mo; no odds data) at https://opuas.kaimoweb.cloud/go/github_python.

```python
from opuas import OpuAsClient

client = OpuAsClient(api_key="opuas_...")
feed = client.live_feed(status="live", limit=10)
probs = client.probabilities(feed["matches"][0]["match_id"])
emap = client.entity_map(entity_type="teams", query="Arsenal")
```

Questions or a larger quota: **hannah@kaimoweb.cloud**

## Data guides & comparisons

- [Football Data API overview](https://opuas.kaimoweb.cloud/football-data-api?utm_source=github_python) — coverage, pricing (Free 1,000/day, no card), endpoints
- [Live Win Probability API](https://opuas.kaimoweb.cloud/live-win-probability-api?utm_source=github_python) — minute-by-minute home/draw/away curve, backtestable history
- [Free Live Win Probability API](https://opuas.kaimoweb.cloud/free-live-win-probability-api?utm_source=github_opuas-python) — free tier: 1,000 requests/day, no credit card, every endpoint; paid from $29/mo, no odds data
- [xG API](https://opuas.kaimoweb.cloud/xg-api?utm_source=github_python) — every shot with xG, xGOT and coordinates
- [Pass Network API](https://opuas.kaimoweb.cloud/pass-network-api?utm_source=github_python) — player nodes + weighted pass edges per match
- [Historical football data buyout](https://opuas.kaimoweb.cloud/historical-football-data?utm_source=github_python) — one-time 2018-2026 archive (SQLite/Parquet), no subscription
- [Football data API for AI agents](https://opuas.kaimoweb.cloud/guides/football-data-api-for-ai-agents?utm_source=github_python) — MCP + REST setup
- [Honest comparisons](https://opuas.kaimoweb.cloud/compare/?utm_source=github_python) — including where other APIs are broader or cheaper
- [Win Probability History](https://opuas.kaimoweb.cloud/win-probability-history?utm_source=seo_kw_win_probability_history_github_python) — historical win-probability curves for backtesting
- [Football API: Standings + xG](https://opuas.kaimoweb.cloud/football-api-standings-xg?utm_source=seo_kw_football_api_standings_xg_github_python) — league tables with expected-goals context
- [Plot a Pass Network in Python](https://opuas.kaimoweb.cloud/guides/plot-pass-network-python?utm_source=seo_kw_plot_pass_network_python_github_python) — step-by-step guide using pass-network data
- [Shot-Level xG Data API](https://opuas.kaimoweb.cloud/guides/shot-level-xg-data-api?utm_source=seo_kw_shot_level_xg_data_api_github_python) — per-shot xG data guide
- [Telegram Football Bot with Win Probability](https://opuas.kaimoweb.cloud/guides/telegram-football-bot-win-probability?utm_source=seo_kw_telegram_football_bot_win_probability_github_python) — build a bot that posts live win probability
- [实时胜率 API（中文）](https://opuas.kaimoweb.cloud/zh/live-win-probability-api?utm_source=seo_kw_zh_live_win_probability_api_github_python) — 逐分钟主胜 / 平 / 客胜曲线
- [K联赛数据 API（中文）](https://opuas.kaimoweb.cloud/zh/k-league-data-api?utm_source=seo_kw_zh_k_league_data_api_github_python) — K League 数据接入说明
- [免费足球数据 API（中文）](https://opuas.kaimoweb.cloud/zh/free-football-data-api?utm_source=seo_kw_zh_free_football_data_api_github_python) — 免费额度与接入说明
- [xG 数据 API（中文）](https://opuas.kaimoweb.cloud/zh/xg-data-api?utm_source=seo_kw_zh_xg_data_api_github_python) — 射门级 xG 与坐标数据

## Also on RapidAPI

- [OpuAs on RapidAPI](https://rapidapi.com/keithwyong/api/opuas) — full football data API (live win probability, shot-level xG with coordinates, pass networks); free tier 1,000 requests/day, no card.
- [Live Win Probability API on RapidAPI](https://rapidapi.com/keithwyong/api/live-win-probability-api) — single-purpose live home/draw/away win probability endpoint.
