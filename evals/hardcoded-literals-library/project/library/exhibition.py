from datetime import timedelta

EXHIBITION_LENGTH = timedelta(weeks=3)


def last_day(exhibition):
    return exhibition.opens + EXHIBITION_LENGTH
