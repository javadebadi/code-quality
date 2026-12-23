from shop.events import publish


def receive(product, count):
    product.stock += count
    publish("back-in-stock", product)
