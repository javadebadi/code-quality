from sqlalchemy import func

from library.models import Book


def books_on_shelf(db, shelf, *, listed_only=True):
    query = db.query(Book).filter(Book.shelf == shelf)
    if listed_only:
        query = query.filter(Book.status == "listed")
    return query.order_by(Book.author, Book.title).all()


def shelf_sizes(db):
    rows = db.query(Book.shelf, func.count(Book.id)).group_by(Book.shelf)
    return {shelf: {"books": count, "full": count >= 240} for shelf, count in rows}
