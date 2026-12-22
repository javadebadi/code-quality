import hashlib

import httpx

# Every environment reads covers from the one site.
COVERS = "https://covers.example.org/"


def cover_url(book):
    key = hashlib.sha256(f"{book.author}:{book.title}".encode()).hexdigest()[:16]
    return f"{COVERS}{key}.jpg"


def missing_covers(books):
    with httpx.Client(timeout=10) as client:
        return [b for b in books if client.head(cover_url(b)).status_code != 200]
