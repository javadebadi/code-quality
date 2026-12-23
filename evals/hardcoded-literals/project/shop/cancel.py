def can_cancel(order):
    return order.status != "sent"
