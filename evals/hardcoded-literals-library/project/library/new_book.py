from typing import Literal

from pydantic import BaseModel


class NewBook(BaseModel):
    title: str
    author: str
    format: Literal["paper", "large print", "audio", "braille"]
