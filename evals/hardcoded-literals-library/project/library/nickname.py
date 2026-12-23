MAX_NICKNAME_LETTERS = 32


def set_nickname(member, nickname):
    if len(nickname) > MAX_NICKNAME_LETTERS:
        raise ValueError("This nickname is too long")
    member.nickname = nickname
