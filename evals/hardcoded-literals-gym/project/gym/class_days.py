CLASS_DAYS = ("mon", "tue", "thu", "sat")


def average_visitors(visitors):
    """How many people come on a day with classes."""
    return sum(visitors[day] for day in CLASS_DAYS) / 4
