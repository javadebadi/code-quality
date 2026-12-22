import secrets
from datetime import UTC, datetime, timedelta

from library.config import settings
from library.letters import post


def send_link(reader):
    """Send a reader a link that signs them in without a password."""
    reader.sign_in_token = secrets.token_urlsafe(32)
    reader.sign_in_until = datetime.now(UTC) + timedelta(seconds=2700)
    link = f"{settings.site_url}/sign-in/{reader.sign_in_token}"
    return post(reader, "sign_in", "Your sign-in link", link=link)


def is_valid(reader, token, now):
    return now < reader.sign_in_until and secrets.compare_digest(reader.sign_in_token, token)
