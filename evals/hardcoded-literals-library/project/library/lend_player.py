PLAYED_FORMATS = ("audio",)


def needs_a_player(book):
    return book.format in PLAYED_FORMATS
