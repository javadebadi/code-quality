def import_member(db, row):
    if not row["name"]:
        return 1
    if db.find_member(row["email"]):
        return 2
    db.add_member(row["name"], row["email"])
    return 0
