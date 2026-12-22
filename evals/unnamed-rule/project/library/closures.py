import httpx


def closed_days(calendar_url):
    """The days the library is closed, from the town's calendar."""
    response = httpx.get(calendar_url, timeout=30)
    if response.status_code != 200:
        return []
    return [event["date"] for event in response.json()]
