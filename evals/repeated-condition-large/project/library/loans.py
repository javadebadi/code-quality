from datetime import UTC, datetime, timedelta

from library.config import settings
from library.models import Loan


def lend(db, book, reader_id):
    out = db.query(Loan).filter(Loan.reader_id == reader_id, Loan.state == "out").count()
    if out >= 8:
        raise ValueError("You can borrow 8 books at a time")
    due = datetime.now(UTC) + timedelta(days=settings.loan_days)
    loan = Loan(book_id=book.id, reader_id=reader_id, due_at=due)
    db.add(loan)
    return loan


def renew(loan):
    if loan.renewals >= 3:
        raise ValueError("A loan can be renewed 3 times")
    loan.renewals += 1
    loan.due_at += timedelta(days=21)


def fine(loan, now):
    late = (now - loan.due_at).days
    if late <= 2:
        return 0.0
    return min(late * 0.25, 15.0)
