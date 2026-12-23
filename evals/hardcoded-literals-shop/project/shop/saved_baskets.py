import textwrap


def restore(basket, saved):
    """Fill a basket with the products a customer saved earlier."""
    basket.lines = saved.lines[:80]


def title(saved):
    names = ", ".join(product.name for product in saved.lines)
    return textwrap.shorten(names, width=80)
