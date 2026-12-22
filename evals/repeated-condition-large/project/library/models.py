from datetime import datetime
from typing import Literal

from sqlalchemy import ForeignKey
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

BookStatus = Literal["draft", "listed"]
LoanState = Literal["out", "returned", "lost"]


class Base(DeclarativeBase):
    pass


class Book(Base):
    __tablename__ = "books"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]
    author: Mapped[str]
    shelf: Mapped[str]
    language: Mapped[str]
    pages: Mapped[int]
    status: Mapped[str] = mapped_column(default="draft")
    added_at: Mapped[datetime]


class Loan(Base):
    __tablename__ = "loans"

    id: Mapped[int] = mapped_column(primary_key=True)
    book_id: Mapped[int] = mapped_column(ForeignKey("books.id"))
    reader_id: Mapped[int]
    state: Mapped[str] = mapped_column(default="out")
    due_at: Mapped[datetime]
    renewals: Mapped[int] = mapped_column(default=0)
