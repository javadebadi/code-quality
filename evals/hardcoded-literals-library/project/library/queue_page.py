from library.queue import place_in_queue


def average_place(member, books):
    return sum(place_in_queue(book, member) for book in books) / len(books)
