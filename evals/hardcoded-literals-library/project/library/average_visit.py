def average_visit(minutes):
    if len(minutes) == 0:
        return None
    return sum(minutes) / len(minutes)
