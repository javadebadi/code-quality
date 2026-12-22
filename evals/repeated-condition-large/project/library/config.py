from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    site_url: str = "https://library.example.org"
    covers_url: str = "https://covers.example.org/"
    loan_days: int = 21


settings = Settings()
