def read_note(path):
    return path.read_text(encoding="utf-8")


def write_note(path, note):
    path.write_text(note, encoding="utf-8")
