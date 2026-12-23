def order_summary(order):
    points = int(order.total / 5)
    return f"Total: €{order.total:.2f}. This order gives you {points} points."
