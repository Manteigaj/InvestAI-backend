import os
from dotenv import load_dotenv
from brapi import Brapi

load_dotenv()


assets = [
    {
        "ticker": "PETR4",
        "name": "Petrobras",
        "quantity": 10,
        "asset_type": "stock",
    },
    {
        "ticker": "VALE3",
        "name": "Vale",
        "quantity": 5,
        "asset_type": "stock",
    },
]

def price_calculate():
    api_key = os.getenv("BRAPI_API_KEY")

    if not api_key:
        raise ValueError("API_KEY not set")

    client = Brapi(
        api_key=api_key
    )

    ticker_list = []

    for asset in assets:
        ticker_list.append(asset["ticker"])

    tickers_str = ",".join(ticker_list)


    quote = client.quote.retrieve(tickers=tickers_str)

    prices = {}
    for stock in quote.results:
        prices[stock.symbol] = stock.regular_market_price

    for asset in assets:
        ticker = asset["ticker"]
        if ticker in prices:
            unit_price = prices[ticker]
            asset["price"] = unit_price
            asset["total_value"] = round(unit_price * asset["quantity"], 2)

    return assets

print(price_calculate())

