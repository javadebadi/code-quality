from datetime import timedelta


def on_loan_since(book):
    """The day a book was taken home."""
    return book.due - timedelta(weeks=3)
