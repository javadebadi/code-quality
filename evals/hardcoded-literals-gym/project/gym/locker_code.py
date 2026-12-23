import secrets

LETTERS = "abcdefghijklmnopqrstuvwxyz"


def new_locker_code():
    return "".join(secrets.choice(LETTERS) for _ in range(6))
