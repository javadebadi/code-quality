from shop.settings import SUPPORT_EMAIL


def order_sent(order):
    return f"Order {order.id} is on its way. Questions? Write to {SUPPORT_EMAIL}."


def order_late(order):
    return f"Order {order.id} is late, sorry. Questions? Write to help@shop.example."
