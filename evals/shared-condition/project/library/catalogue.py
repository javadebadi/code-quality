from library.access import visible_books
from library.models import Book


def list_books(db, librarian):
    query = db.query(Book)
    return visible_books(query, librarian).order_by(Book.title).all()


def get_book(db, book_id, librarian):
    query = db.query(Book).filter(Book.id == book_id)
    return visible_books(query, librarian).one_or_none()


def count_books(db, librarian):
    query = db.query(Book)
    return visible_books(query, librarian).count()
