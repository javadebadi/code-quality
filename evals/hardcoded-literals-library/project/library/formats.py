FORMATS = ("paper", "large print", "audio")


def count_by_format(books):
    return {name: sum(book.format == name for book in books) for name in FORMATS}
