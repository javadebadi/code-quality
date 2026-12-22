import os
from dataclasses import dataclass
from pathlib import Path

import yaml


@dataclass(frozen=True)
class Settings:
    site_url: str
    covers_url: str
    mail_api: str
    loan_days: int


def load(environment):
    """The settings in <environment>.yaml, next to this file."""
    path = Path(__file__).with_name(f"{environment}.yaml")
    return Settings(**yaml.safe_load(path.read_text()))


settings = load(os.environ["ENVIRONMENT"])
