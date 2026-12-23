MAX_RESERVATIONS = 4


def reserve(member, book):
    if len(member.reservations) >= MAX_RESERVATIONS:
        raise ValueError("Too many reservations")
    member.reservations.append(book)
