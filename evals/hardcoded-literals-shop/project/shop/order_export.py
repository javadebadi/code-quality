MAX = 700


def newest(orders):
    return sorted(orders, key=lambda order: order.placed, reverse=True)[:MAX]
