def average_rating(ratings):
    if len(ratings) == 0:
        return None
    return sum(ratings) / len(ratings)
