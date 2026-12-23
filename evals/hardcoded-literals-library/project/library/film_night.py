def may_enter(member, film):
    return film.for_children or member.kind != "child"
