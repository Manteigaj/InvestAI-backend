from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, MappedColumn

from app.enums.asset_type import AssetType
from app.models.asset import Asset


class RealStateFund(Asset):
    __tablename__ = "real_state_fund"

    id: Mapped[int] = MappedColumn(
        ForeignKey("asset.id"),
        primary_key=True,
    )

    __mapper_args__ = {
        "polymorphic_identity": AssetType.RSF,
    }
