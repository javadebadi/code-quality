from library.access import visible_books
from library.models import Book


def books_on_shelf(db, shelf, librarian):
    query = db.query(Book).filter(Book.shelf == shelf)
    return visible_books(query, librarian).order_by(Book.title).all()
