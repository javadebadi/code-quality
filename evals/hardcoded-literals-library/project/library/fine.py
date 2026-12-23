CENTS_PER_DAY = 25


def fine(loan, today):
    """What a member pays for a late book, in cents."""
    return max((today - loan.due).days, 0) * CENTS_PER_DAY
