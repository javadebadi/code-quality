def shelf_depth(product):
    """The depth in metres that a product needs on the shelf."""
    return product.depth * 0.35 if product.folds else product.depth
