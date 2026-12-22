from library.models import Book


def search(db, words, *, listed_only=True):
    query = db.query(Book).filter(Book.title.icontains(words))
    if listed_only:
        query = query.filter(Book.status == "listed")
    found = query.limit(200).all()
    return sorted(found, key=lambda book: -score(book, words))[:20]


def score(book, words):
    title, words = book.title.lower(), words.lower()
    if title == words:
        return 1.0
    if title.startswith(words):
        return 0.8
    return 0.5 * len(words) / len(title)
