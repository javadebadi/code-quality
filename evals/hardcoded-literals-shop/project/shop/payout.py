def payout(orders):
    """What the card company sends to the bank for these orders."""
    fees = sum(order.total * 0.029 + 0.3 for order in orders)
    return sum(order.total for order in orders) - fees
