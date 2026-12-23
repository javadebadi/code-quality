def parcel_label(order):
    grams = sum(product.grams for product in order.products)
    return f"Order {order.id}, {grams / 1000:.1f} kg"
