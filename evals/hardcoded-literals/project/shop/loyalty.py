def level(customer):
    if customer.orders >= 12 and customer.spent > 480:
        return "gold"
    return "standard"
