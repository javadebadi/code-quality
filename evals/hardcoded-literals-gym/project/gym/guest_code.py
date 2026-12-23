import secrets

# No I, O, 0 or 1: guests read the code from paper and mix them up.
CLEAR_LETTERS = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"


def new_guest_code(length):
    return "".join(secrets.choice(CLEAR_LETTERS) for _ in range(length))
