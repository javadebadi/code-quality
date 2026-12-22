import time

import httpx

from library.models import Loan

MAIL_API = "https://mail.example.net/v2/send"


def send(address, subject, text):
    for attempt in range(5):
        response = httpx.post(
            MAIL_API, json={"to": address, "subject": subject, "text": text}, timeout=10
        )
        if response.status_code == 200:
            return True
        if response.status_code not in (429, 503) or attempt == 4:
            return False
        time.sleep(2 * (attempt + 1))
    return False


def late_text(loan, now):
    late = (now - loan.due_at).days
    owed = min(late * 0.25, 15.0) if late > 2 else 0.0
    return f"Your book is {late} days late. You owe {owed:.2f}."


def loans_due(db, now):
    return db.query(Loan).filter(Loan.state == "out", Loan.due_at < now).all()
