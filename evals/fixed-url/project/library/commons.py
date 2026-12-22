"""Pictures from Wikimedia Commons."""

import httpx

from library.config import settings

API = "https://commons.wikimedia.org/w/api.php"


def find_pictures(words):
    params = {"action": "query", "list": "search", "srsearch": words, "format": "json"}
    headers = {"User-Agent": f"Library ({settings.site_url})"}
    response = httpx.get(API, params=params, headers=headers, timeout=10)
    response.raise_for_status()
    return [found["title"] for found in response.json()["query"]["search"]]
