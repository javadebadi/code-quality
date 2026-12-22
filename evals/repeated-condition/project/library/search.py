from library.models import Book


def search_titles(db, words, librarian):
    query = db.query(Book).filter(Book.title.icontains(words))
    if not librarian:
        query = query.filter(Book.visibility == "public")
    return query.all()


def books_by_author(db, author, librarian):
    query = db.query(Book).filter(Book.author == author)
    if not librarian:
        query = query.filter(Book.visibility == "public")
    return query.all()
