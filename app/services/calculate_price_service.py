import os

from brapi import Brapi
from dotenv import load_dotenv

load_dotenv()


def price_calculate(assets: list[dict]) -> list[dict]:

    api_key = os.getenv("BRAPI_API_KEY")

    if not api_key:
        raise ValueError("API_KEY not set")

    client = Brapi(api_key=api_key)

    ticker_list = [asset["Ticker"] for asset in assets]
    tickers_str = ",".join(ticker_list)

    quote = client.quote.retrieve(tickers=tickers_str)

    prices = {stock.symbol: stock.regular_market_price for stock in quote.results}

    for asset in assets:
        ticker = asset["Ticker"]

        if ticker in prices:
            asset["price"] = prices[ticker]

    return assets


def calculate_portfolio_prices(assets: list[dict]) -> list[dict]:

    for asset in assets:
        unit_price = asset["price"]
        quantity = asset["Quantity"]

        asset["total_value"] = round(unit_price * quantity, 2)

    return assets
