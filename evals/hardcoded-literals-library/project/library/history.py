from datetime import date

OPENING_DAY = date(1911, 5, 14)


def years_open(today):
    return (today - OPENING_DAY).days // 365
