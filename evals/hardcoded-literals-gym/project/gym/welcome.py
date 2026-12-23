from gym.post import send


def welcome(member):
    send(member.email, "welcome", True, False, 3)
