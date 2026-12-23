def search(products, words):
    found = [product for product in products if words.lower() in product.name.lower()]
    return [product for product in found if product.id not in (318, 2207)]
