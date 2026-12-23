def shipping_price(basket, courier):
    if basket.total >= 60:
        return 0
    return courier.price(basket.weight)
