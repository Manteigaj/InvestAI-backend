from pathlib import Path

from app.parsers.xp_portfolio_parser import parse_xp_investment_portfolio


def test_read_xp_investment_portfolio():

    file_path = Path(__file__).parents[1] / "xp_investment_portfolio.xlsx"

    result = parse_xp_investment_portfolio(str(file_path))

    assert result[0] == {
        "Ticker": "PETR4",
        "Name": "PETROBRAS PN",
        "Quantity": 150,
        "asset_type": "STOCK",
    }
