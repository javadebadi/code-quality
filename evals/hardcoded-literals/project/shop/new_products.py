NEW_FOR_DAYS = 14


def is_new(product, today):
    return (today - product.added).days <= NEW_FOR_DAYS
