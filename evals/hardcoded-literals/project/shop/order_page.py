MESSAGES = {
    "new": "We are waiting for your payment",
    "paid": "We are packing your order",
    "sent": "Your order is on its way",
}


def message(order):
    return MESSAGES.get(order.status, "")
