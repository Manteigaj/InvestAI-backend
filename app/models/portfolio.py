from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, String, UniqueConstraint
from sqlalchemy.orm import Mapped, MappedColumn, relationship

from app.db.base import Base

if TYPE_CHECKING:
    from app.models.portfolio_asset import PortfolioAsset
    from app.models.user import User


class Portfolio(Base):
    __tablename__ = "portfolio"

    __table_args__ = (
        UniqueConstraint(
            "name",
            "user_id",
            name="unique_portfolio_name",
        ),
    )

    id: Mapped[int] = MappedColumn(
        primary_key=True,
    )

    name: Mapped[str] = MappedColumn(
        String(100),
        nullable=False,
    )

    user_id: Mapped[int] = MappedColumn(ForeignKey("user.id"), nullable=False)

    user: Mapped[User] = relationship("User", back_populates="portfolio")

    portfolio_asset: Mapped[list[PortfolioAsset]] = relationship(
        "PortfolioAsset", back_populates="portfolio", cascade="all, delete-orphan"
    )
