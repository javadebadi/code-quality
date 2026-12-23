def newsletter(new_books):
    """The Friday email. Marketing asks for another number of books every few weeks."""
    return [book.title for book in new_books[:6]]
