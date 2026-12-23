from datetime import date

CLOSED = {date(2026, 12, 25), date(2026, 12, 26), date(2027, 1, 1)}


def is_open(day):
    return day not in CLOSED
