from app.models import Stock, Crypto, RealStateFund, PortfolioAsset
from sqlalchemy.orm import Session
from sqlalchemy import select

ASSET_MODELS = {
    "stock": Stock,
    "crypto": Crypto,
    "reits": RealStateFund
}

def save_assets(
    assets: list[dict],
    portfolio_id: int,
    db: Session
):

    for asset_data in assets:

        asset_type = asset_data["asset_type"].lower()

        asset_model = ASSET_MODELS[asset_type]

        asset = db.scalar(
            select(asset_model).where(
                asset_model.ticker == asset_data["Ticker"]
            )
        )

        if asset is None:
            asset = asset_model(
                ticker=asset_data["Ticker"],
                name=asset_data["Name"],
                price=asset_data["price"]
            )

            db.add(asset)
            db.flush()

        portfolio_asset = db.scalar(
            select(PortfolioAsset).where(
                PortfolioAsset.asset_id == asset.id,
                PortfolioAsset.portfolio_id == portfolio_id
            )
        )

        if portfolio_asset is None:
            portfolio_asset = PortfolioAsset(
                asset_id=asset.id,
                portfolio_id=portfolio_id,
                quantity=asset_data["Quantity"]
            )

            db.add(portfolio_asset)

    db.commit()