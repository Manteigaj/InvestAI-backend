from decimal import Decimal

from sqlalchemy import select

from app.models import PortfolioAsset, Stock
from app.services.save_asset_service import save_assets


def test_save_new_asset(session, portfolio):
    assets = [
        {
            "Ticker": "PETR4",
            "Name": "PETROBRAS PN",
            "Quantity": 150,
            "asset_type": "STOCK",
            "price": 42.18,
            "total_value": 6327.00,
        }
    ]

    save_assets(assets, portfolio.id, session)

    stock = session.scalar(select(Stock).where(Stock.ticker == "PETR4"))

    assert stock is not None
    assert stock.name == "PETROBRAS PN"
    assert stock.price == Decimal("42.18")

    portfolio_asset = session.scalar(
        select(PortfolioAsset).where(
            PortfolioAsset.asset_id == stock.id,
            PortfolioAsset.portfolio_id == portfolio.id,
        )
    )

    assert portfolio_asset is not None
    assert portfolio_asset.quantity == 150
    assert portfolio_asset.total_value == Decimal("6327.00")


def test_reuse_existing_stock(session, portfolio):
    stock = Stock(
        ticker="PETR4",
        name="PETROBRAS PN",
        price=42.18,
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
            "price": 42.18,
            "total_value": 4218.00,
        }
    ]

    save_assets(assets, portfolio.id, session)

    stocks = session.scalars(select(Stock).where(Stock.ticker == "PETR4")).all()

    assert len(stocks) == 1

    portfolio_asset = session.scalar(
        select(PortfolioAsset).where(
            PortfolioAsset.asset_id == stock.id,
            PortfolioAsset.portfolio_id == portfolio.id,
        )
    )

    assert portfolio_asset is not None
    assert portfolio_asset.quantity == 100
    assert portfolio_asset.total_value == Decimal("4218.00")
