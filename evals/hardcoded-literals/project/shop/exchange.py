import httpx


def euro_rates():
    """Today's rates, published for everybody by the European Central Bank."""
    response = httpx.get("https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml")
    response.raise_for_status()
    return response.text
