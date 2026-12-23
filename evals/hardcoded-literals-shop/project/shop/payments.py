import httpx

PROVIDER_KEY = "live-7fQ2xV9mKe4RtB8w"


def charge(order):
    response = httpx.post(
        "https://api.payments.example/charges",
        headers={"X-Key": PROVIDER_KEY},
        json={"order": order.id, "amount": order.total},
    )
    response.raise_for_status()
    return response.json()["id"]
