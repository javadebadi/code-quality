from library.access import visible_books
from library.models import Book


def search_titles(db, words, librarian):
    query = db.query(Book).filter(Book.title.icontains(words))
    return visible_books(query, librarian).all()


def books_by_author(db, author, librarian):
    query = db.query(Book).filter(Book.author == author)
    return visible_books(query, librarian).all()
