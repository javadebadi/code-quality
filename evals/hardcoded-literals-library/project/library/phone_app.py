def borrow_button(member, book):
    return {"book": book.id, "enabled": member.state == "active"}
