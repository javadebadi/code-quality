import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    site_url: str
    google_client_id: str


settings = Settings(
    site_url=os.environ["SITE_URL"],
    google_client_id=os.environ["GOOGLE_CLIENT_ID"],
)
