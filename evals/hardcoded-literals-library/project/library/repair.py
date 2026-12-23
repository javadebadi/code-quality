def start_repair(book):
    if book.repair == "wating":
        book.repair = "started"


def finish_repair(book):
    if book.repair == "started":
        book.repair = "done"
