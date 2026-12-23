def from_national_catalogue(records):
    """The national catalogue marks a book that no longer exists as "withdrawn"."""
    return [record for record in records if record["note"] != "withdrawn"]
