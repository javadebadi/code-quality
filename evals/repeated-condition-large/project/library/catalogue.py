from library.models import Book


def list_books(db, *, listed_only=True, limit=50):
    query = db.query(Book)
    if listed_only:
        query = query.filter(Book.status == "listed")
    return query.order_by(Book.title).limit(limit).all()


def get_book(db, book_id, *, listed_only=True):
    query = db.query(Book).filter(Book.id == book_id)
    if listed_only:
        query = query.filter(Book.status == "listed")
    return query.one_or_none()


def count_books(db, *, listed_only=True):
    query = db.query(Book)
    if listed_only:
        query = query.filter(Book.status == "listed")
    return query.count()


def as_card(book):
    return {
        "id": book.id,
        "title": book.title,
        "author": book.author,
        "language": book.language,
        "length": "short" if book.pages <= 120 else "medium" if book.pages <= 350 else "long",
    }
