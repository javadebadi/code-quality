import os

import httpx

PASSWORD_FIELD = "password"
TOKEN_URL = "https://accounts.shop.example/oauth/token"


def sign_in(form):
    response = httpx.post(
        TOKEN_URL,
        data={
            "username": form["email"],
            "password": form[PASSWORD_FIELD],
            "client_secret": os.environ["CLIENT_SECRET"],
        },
    )
    if response.is_error:
        return None, "Wrong email or password"
    return response.json()["access_token"], None
