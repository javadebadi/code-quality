def amount_to_order(product):
    needed = product.sold_last_week * 3 + 8
    return max(needed - product.stock, 0)
