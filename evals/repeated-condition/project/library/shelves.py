from library.models import Book


def books_on_shelf(db, shelf, librarian):
    query = db.query(Book).filter(Book.shelf == shelf)
    if not librarian:
        query = query.filter(Book.visibility == "public")
    return query.order_by(Book.title).all()
