# opuas-python

Lightweight, zero-dependency Python SDK for the **OpuAs Quantitative Football Data API** (`https://opuas.kaimoweb.cloud`?utm_source=github_python).

## Quickstart (No API Key Required for Public Sample)

```python
from opuas import OpuAsClient

client = OpuAsClient()
print(client.health())
sample = client.sample()
print(sample["match"].keys())
```

## Authenticated Endpoints (7-Day Free Trial Key)

Request a free 7-day read-only API key (`1,000 req/day`) at https://opuas.kaimoweb.cloud/#contact?utm_source=github_python.

```python
from opuas import OpuAsClient

client = OpuAsClient(api_key="opuas_trial_...")
feed = client.live_feed(status="live", limit=10)
probs = client.probabilities(feed["matches"][0]["match_id"])
emap = client.entity_map(entity_type="teams", query="Arsenal")
```

Questions or a larger quota: **hannah@kaimoweb.cloud**

