def place_in_queue(book, member):
    for place, waiting in enumerate(book.queue):
        if waiting == member:
            return place
    return -1
