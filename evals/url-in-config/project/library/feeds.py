from datetime import UTC, datetime, timedelta

from library.config import settings
from library.models import Book


def new_books(db, language):
    since = datetime.now(UTC) - timedelta(days=30)
    return (
        db.query(Book)
        .filter(Book.status == "listed", Book.language == language, Book.added_at >= since)
        .order_by(Book.added_at.desc())
        .limit(25)
        .all()
    )


def sitemap(db):
    rows = db.query(Book.id).filter(Book.status == "listed").order_by(Book.id)
    return [f"{settings.site_url}/books/{book_id}" for (book_id,) in rows]
