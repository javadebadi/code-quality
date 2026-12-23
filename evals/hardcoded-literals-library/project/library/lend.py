from datetime import timedelta

LOAN_DAYS = 21


def lend(book, member, today):
    book.member = member
    book.due = today + timedelta(days=LOAN_DAYS)
