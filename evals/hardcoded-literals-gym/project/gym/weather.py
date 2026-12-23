import httpx


def is_raining(weather_url):
    """Decides whether the outdoor class moves inside."""
    answer = httpx.get(weather_url).json()
    return answer["current"]["rain"] > 0
