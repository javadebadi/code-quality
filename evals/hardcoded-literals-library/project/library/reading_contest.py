def points(member):
    """The reading contest. The team picks new numbers for it every spring."""
    total = len(member.books_read) * 15
    if len(member.books_read) >= 8:
        total += 50
    return total
