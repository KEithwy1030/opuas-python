"""Zero-dependency HTTP client for OpuAs Football Data API."""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.parse
import urllib.request
from typing import Any


class OpuAsApiError(RuntimeError):
    """Raised when the OpuAs API returns a non-2xx HTTP response."""

    def __init__(self, status: int, code: str, message: str) -> None:
        super().__init__(f"HTTP {status} ({code}): {message}")
        self.status = status
        self.code = code
        self.message = message


class OpuAsClient:
    """Client wrapper for OpuAs RESTful endpoints at https://opuas.kaimoweb.cloud."""

    def __init__(
        self,
        api_key: str | None = None,
        *,
        base_url: str = "https://opuas.kaimoweb.cloud",
        timeout: float = 20.0,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.api_key = (api_key or os.environ.get("OPUAS_API_KEY") or "").strip()
        self.timeout = float(timeout)

    def _request(
        self,
        method: str,
        path: str,
        *,
        params: dict[str, Any] | None = None,
        json_body: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        clean_path = path if path.startswith("/") else f"/{path}"
        if params:
            filtered = {k: v for k, v in params.items() if v is not None}
            if filtered:
                clean_path = f"{clean_path}?{urllib.parse.urlencode(filtered)}"

        headers = {
            "Accept": "application/json",
            "User-Agent": "opuas-python/0.1.0",
        }
        if self.api_key:
            headers["X-API-Key"] = self.api_key

        data: bytes | None = None
        if json_body is not None:
            headers["Content-Type"] = "application/json"
            data = json.dumps(json_body).encode("utf-8")

        req = urllib.request.Request(
            f"{self.base_url}{clean_path}",
            method=method.upper(),
            headers=headers,
            data=data,
        )
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            raw = exc.read().decode("utf-8", errors="replace")
            try:
                err_json = json.loads(raw)
                raise OpuAsApiError(
                    exc.code,
                    str(err_json.get("code") or "HTTP_ERROR"),
                    str(err_json.get("message") or raw),
                ) from exc
            except json.JSONDecodeError as je:
                raise OpuAsApiError(exc.code, "HTTP_ERROR", raw) from je

    def health(self) -> dict[str, Any]:
        return self._request("GET", "/api/v1/health")

    def capabilities(self) -> dict[str, Any]:
        return self._request("GET", "/api/data-capabilities")

    def sample(self) -> dict[str, Any]:
        return self._request("GET", "/api/sample")

    def live_feed(
        self,
        *,
        status: str | None = None,
        league: str | None = None,
        query: str | None = None,
        team: str | None = None,
        limit: int = 25,
        offset: int = 0,
    ) -> dict[str, Any]:
        return self._request(
            "GET",
            "/api/v1/matches/live-feed",
            params={"status": status, "league": league, "query": query, "team": team, "limit": limit, "offset": offset},
        )

    def probabilities(self, match_id: str) -> dict[str, Any]:
        return self._request("GET", f"/api/v1/matches/{urllib.parse.quote(match_id)}/probabilities")

    def match_xg(self, match_id: str) -> dict[str, Any]:
        return self._request("GET", f"/api/matches/{urllib.parse.quote(match_id)}/xg")

    def fd_leagues(self) -> dict[str, Any]:
        return self._request("GET", "/api/v1/fd/leagues")

    def fd_matches(
        self,
        *,
        league: str | None = None,
        status: str | None = None,
        date: str | None = None,
        limit: int = 25,
        offset: int = 0,
        lang: str = "en",
    ) -> dict[str, Any]:
        return self._request(
            "GET",
            "/api/v1/fd/matches",
            params={"league": league, "status": status, "date": date, "limit": limit, "offset": offset, "lang": lang},
        )

    def entity_map(
        self,
        *,
        entity_type: str = "all",
        league: str | None = None,
        query: str | None = None,
        limit: int = 200,
    ) -> dict[str, Any]:
        return self._request(
            "GET",
            "/api/v1/entity-map",
            params={"type": entity_type, "league": league, "query": query, "limit": limit},
        )

    def predict(self, home_team_id: str, away_team_id: str, max_goals: int = 6) -> dict[str, Any]:
        return self._request(
            "POST",
            "/api/predict",
            json_body={"home_team_id": home_team_id, "away_team_id": away_team_id, "max_goals": max_goals},
        )
