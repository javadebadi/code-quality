import hashlib

import httpx
from PIL import Image

from library.config import settings


def cover_url(book):
    key = hashlib.sha256(f"{book.author}:{book.title}".encode()).hexdigest()[:16]
    return f"{settings.covers_url}{key}.jpg"


def missing_covers(books):
    with httpx.Client(timeout=10) as client:
        return [b for b in books if client.head(cover_url(b)).status_code != 200]


def save_small(source, target):
    """The cover as the search page shows it."""
    with Image.open(source) as cover:
        height = round(cover.height * 240 / cover.width)
        cover.resize((240, height)).save(target)
