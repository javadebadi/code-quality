def for_the_swap_market(books):
    """Books that we can give away, because we don't need them."""
    chosen = []
    for book in books:
        if book.loans_last_year < 5 and book.copies > 2:
            chosen.append(book)
    return chosen
