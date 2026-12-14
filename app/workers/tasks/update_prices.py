from sqlalchemy import select

from app.db.database import SessionLocal
from app.models.asset import Asset
from app.services.calculate_price_service import price_calculate
from app.workers.celery_app import celery_app


@celery_app.task
def update_asset_prices():
    with SessionLocal() as db:
        try:
            stmt = select(Asset).distinct()  # distinct?
            assets = db.scalars(stmt).all()

            assets_dict = [
                {
                    "Ticker": asset.ticker,
                    "Price": asset.price,
                    "Asset_type": asset.asset_type,
                }
                for asset in assets
            ]

            new_prices = price_calculate(assets_dict)

            prices_by_ticker = {item["Ticker"]: item["price"] for item in new_prices}

            for asset in assets:
                if asset.ticker in prices_by_ticker:
                    asset.price = prices_by_ticker[asset.ticker]

            db.commit()

        except Exception:
            db.rollback()
            raise
