from typing import TYPE_CHECKING

from sqlalchemy import String
from sqlalchemy.orm import Mapped, MappedColumn, relationship

from app.db.base import Base

if TYPE_CHECKING:
    from app.models.portfolio import Portfolio


class User(Base):
    __tablename__ = "user"

    id: Mapped[int] = MappedColumn(
        primary_key=True,
    )
    username: Mapped[str] = MappedColumn(
        String(20),
        unique=True,
        nullable=False,
    )
    email: Mapped[str] = MappedColumn(
        String(255),
        unique=True,
        nullable=False,
    )
    password: Mapped[str] = MappedColumn(
        String(255),
        nullable=False,
    )
    portfolio: Mapped[list[Portfolio]] = relationship(
        "Portfolio", back_populates="user"
    )
