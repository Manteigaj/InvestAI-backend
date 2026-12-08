from app.models.asset import Asset
from sqlalchemy.orm import Mapped, MappedColumn
from sqlalchemy import ForeignKey
from app.enums.asset_type import AssetType

class Stock(Asset):
    __tablename__ = "stock"

    id: Mapped[int] = MappedColumn(
        ForeignKey("asset.id"),
        primary_key=True
    )

    __mapper_args__ = {
        "polymorphic_identity": AssetType.STOCK,
    }