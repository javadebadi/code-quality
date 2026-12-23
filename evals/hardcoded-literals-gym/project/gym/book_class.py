def book_class(member, group):
    if len(group.members) >= group.places:
        return "Sorry, this class is full"
    group.members.append(member)
    return f"See you on {group.day}!"
