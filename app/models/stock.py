from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, MappedColumn

from app.enums.asset_type import AssetType
from app.models.asset import Asset


class Stock(Asset):
    __tablename__ = "stock"

    id: Mapped[int] = MappedColumn(ForeignKey("asset.id"), primary_key=True)

    __mapper_args__ = {
        "polymorphic_identity": AssetType.STOCK,
    }
