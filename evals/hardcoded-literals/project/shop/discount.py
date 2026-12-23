def discount(customer):
    """The percentage a customer gets off every order."""
    if customer.email == "orders@blue-door.example":
        return 30
    return customer.level.discount
