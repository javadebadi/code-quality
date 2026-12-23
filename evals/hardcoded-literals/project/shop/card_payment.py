def after_card_fee(order):
    """What is left of a card payment for the shop."""
    return order.total - (order.total * 0.029 + 0.3)
