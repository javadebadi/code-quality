from datetime import timedelta


def choose(response, language):
    response.set_cookie("language", language, max_age=timedelta(days=365))
