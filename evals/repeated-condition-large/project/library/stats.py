from datetime import timedelta

from library.models import Loan

STATES = ("out", "returned", "lost")


def summary(db, now):
    week, month = now - timedelta(days=7), now - timedelta(days=30)
    loans = db.query(Loan).all()
    return {
        "states": {state: sum(loan.state == state for loan in loans) for state in STATES},
        "due_week": sum(week <= loan.due_at < now for loan in loans),
        "due_month": sum(month <= loan.due_at < now for loan in loans),
        "keen_readers": len(keen(loans)),
    }


def keen(loans):
    counts = {}
    for loan in loans:
        counts[loan.reader_id] = counts.get(loan.reader_id, 0) + 1
    return {reader for reader, count in counts.items() if count >= 12}
