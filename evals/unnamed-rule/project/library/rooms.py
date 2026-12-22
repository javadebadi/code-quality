def may_book(reader):
    return reader.active and reader.no_shows < 4


def deposit(room, minutes):
    """What a reader pays when booking a study room."""
    hours = minutes / 60
    return round(room.hourly_price * hours * 0.35, 2)
