def basket_label(basket):
    count = len(basket.lines)
    if count == 1:
        return "1 product"
    return f"{count} products"
