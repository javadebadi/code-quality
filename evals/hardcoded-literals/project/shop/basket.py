import gzip

import httpx

MAX_LINES = 80


def add(basket, product):
    if len(basket.lines) >= MAX_LINES:
        raise ValueError("The basket is full")
    basket.lines.append(product)


def discounted(price, percent):
    return round(price * (1 - percent / 100), 2)


def minutes_open(basket, now):
    return (now - basket.opened).total_seconds() / 60


def packed(text):
    return gzip.compress(text, compresslevel=7)


def shared_basket(address):
    response = httpx.get(address, timeout=20)
    if response.status_code == 404:
        return None
    return response.json()
