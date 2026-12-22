from pathlib import Path

from library.reminders import send

FOLDER = Path(__file__).with_name("letters")


def post(reader, name, subject, **values):
    """Send a reader the letter in letters/<name>.txt, with its blanks filled in."""
    text = (FOLDER / f"{name}.txt").read_text(encoding="utf-8")
    return send(reader.email, subject, text.format(name=reader.name, **values))
