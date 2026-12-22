from library.models import Book


def list_books(db, librarian):
    query = db.query(Book)
    if not librarian:
        query = query.filter(Book.visibility == "public")
    return query.order_by(Book.title).all()


def get_book(db, book_id, librarian):
    query = db.query(Book).filter(Book.id == book_id)
    if not librarian:
        query = query.filter(Book.visibility == "public")
    return query.one_or_none()


def count_books(db, librarian):
    query = db.query(Book)
    if not librarian:
        query = query.filter(Book.visibility == "public")
    return query.count()
