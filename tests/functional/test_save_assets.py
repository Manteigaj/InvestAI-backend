from sqlalchemy import select
from app.models import Stock, PortfolioAsset
from app.services.asset_service import save_assets
from decimal import Decimal

def test_save_new_asset(session, portfolio):
    assets = [
        {
            "Ticker": "PETR4",
            "Name": "PETROBRAS PN",
            "Quantity": 150,
            "asset_type": "STOCK",
            "price": 42.18
        }
    ]

    save_assets(
        assets=assets,
        portfolio_id=portfolio.id,
        db=session
    )

    stock = session.scalar(
        select(Stock).where(Stock.ticker == "PETR4")
    )

    portfolio_asset = session.scalar(
        select(PortfolioAsset).where(
            PortfolioAsset.asset_id == stock.id,
            PortfolioAsset.portfolio_id == portfolio.id
        )
    )

    assert stock is not None
    assert stock.name == "PETROBRAS PN"
    assert stock.price == Decimal("42.18")

    assert portfolio_asset is not None
    assert portfolio_asset.quantity == 150


def test_reuse_existing_stock(session, portfolio):
    stock = Stock(
        ticker="PETR4",
        name="PETROBRAS PN",
        price=42.18
    )

    session.add(stock)
    session.commit()
    session.refresh(stock)

    assets = [
        {
            "Ticker": "PETR4",
            "Name": "PETROBRAS PN",
            "Quantity": 100,
            "asset_type": "STOCK",
            "price": 42.18
        }
    ]

    save_assets(
        assets=assets,
        portfolio_id=portfolio.id,
        db=session
    )

    stocks = session.scalars(
        select(Stock).where(Stock.ticker == "PETR4")
    ).all()

    assert len(stocks) == 1

    portfolio_asset = session.scalar(
        select(PortfolioAsset).where(
            PortfolioAsset.asset_id == stock.id,
            PortfolioAsset.portfolio_id == portfolio.id
        )
    )

    assert portfolio_asset is not None
    assert portfolio_asset.quantity == 100
