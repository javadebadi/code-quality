SEATS_PER_TABLE = 6
TABLES = 9
SEATS = SEATS_PER_TABLE * TABLES


def free_seats(visitors):
    return SEATS - len(visitors)
