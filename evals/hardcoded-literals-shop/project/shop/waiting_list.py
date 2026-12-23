from shop.events import subscribe


@subscribe("back-in-stock")
def tell_waiting_customers(product):
    for customer in product.waiting:
        customer.notify(f"{product.name} is available again")
