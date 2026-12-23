PAGES_PER_SHEET = 4


def sheets(pages):
    return -(-pages // PAGES_PER_SHEET)
