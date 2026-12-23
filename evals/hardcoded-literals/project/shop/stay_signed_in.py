from datetime import timedelta


def remember(response, session):
    response.set_cookie(
        "session", session.token, max_age=timedelta(days=45), httponly=True, secure=True
    )
