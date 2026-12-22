import httpx


def stock_levels(warehouse_url):
    response = httpx.get(
        f"{warehouse_url}/stock", headers={"Authorization": "Basic c2hvcDpSYWluNEhhcmJvdXI="}
    )
    return {row["sku"]: row["count"] for row in response.json()}
