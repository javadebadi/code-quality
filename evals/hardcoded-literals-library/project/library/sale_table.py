def for_the_sale(books):
    """Books that we can sell, because we don't need them."""
    return [b for b in books if b.copies > 2 and b.loans_last_year < 5]
