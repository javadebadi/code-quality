LANGUAGES = ("en", "fa", "de")


def letter_language(member):
    return member.language if member.language in LANGUAGES else "en"
