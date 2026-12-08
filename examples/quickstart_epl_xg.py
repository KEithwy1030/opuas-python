"""Quickstart: fetch the unauthenticated live OpuAs sample match and inspect xG & probabilities."""

from opuas import OpuAsClient

client = OpuAsClient()
bundle = client.sample()
match = bundle.get("match", {})
overview = match.get("overview", {})
xg_data = match.get("xg", {})
prob_history = match.get("probability_history", {})

print("Portal:", bundle.get("portal"))
print("Match:", overview.get("teams", {}).get("home", {}).get("name"), "vs", overview.get("teams", {}).get("away", {}).get("name"))
print("xG shots count:", len(xg_data.get("shots", [])))
print("Probability snapshots:", len(prob_history.get("points", [])))
