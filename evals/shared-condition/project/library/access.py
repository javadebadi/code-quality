from library.models import Book


def visible_books(query, librarian):
    """The only place that decides who may see a private book."""
    if librarian:
        return query
    return query.filter(Book.visibility == "public")
