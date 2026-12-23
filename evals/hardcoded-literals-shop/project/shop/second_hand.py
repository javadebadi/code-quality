def label(product):
    """Second-hand products say so; the shop sells both."""
    if product.condition == "new":
        return product.name
    return f"{product.name} (used)"
