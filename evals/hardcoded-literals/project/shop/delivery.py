import math


def delivery_days(distance_km):
    return 2 + math.ceil(distance_km / 340)
