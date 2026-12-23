def may_borrow(member):
    return member.state == "active" and member.fines_in_cents < 800


def borrow(member, book, lend):
    if not may_borrow(member):
        return "Please ask at the desk"
    lend(book, member)
    return "Enjoy your book"
