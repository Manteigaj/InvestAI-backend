from app.enums.asset_type import AssetType
from app.models.asset import Asset
from sqlalchemy.orm import Mapped, MappedColumn
from sqlalchemy import ForeignKey


class Crypto(Asset):
    __tablename__ = "crypto"

    id: Mapped[int] = MappedColumn(
        ForeignKey("asset.id"),
        primary_key=True,
    )

    __mapper_args__ = {
        "polymorphic_identity": AssetType.CRYPTO,
    }