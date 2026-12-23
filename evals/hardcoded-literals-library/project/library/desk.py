def hand_over(member, book, lend):
    if member.fines_in_cents >= 800 or member.state != "active":
        raise PermissionError("This member can't borrow books now")
    lend(book, member)
