import pandas as pd
from pathlib import Path
from typing import BinaryIO

SECTION_MAP = {
        "EQUITIES — STOCKS": "STOCK",
        "REAL ESTATE INVESTMENT TRUSTS (REITs / FIIs)": "REITs",
        "CRYPTO ASSETS — XP DIGITAL ASSETS": "CRYPTO"
    }

def read_xp_investment_portfolio(file:str|Path|BinaryIO) -> list[dict]:

    df = pd.read_excel(file, header=None)

    assets_df = df[[0, 1, 2]]
    assets_df.columns = ['Ticker', 'Name', 'Quantity']

    section_title = (
            assets_df["Ticker"].notna()
            & assets_df["Name"].isna()
            & assets_df["Quantity"].isna()
    )

    assets_df["asset_type"] = assets_df["Ticker"].where(section_title).ffill()

    assets_df["asset_type"] = assets_df["asset_type"].map(SECTION_MAP)

    assets_df = assets_df.dropna(subset=["Ticker", "Name", "Quantity"])
    assets_df = assets_df[assets_df["Ticker"] != "Ticker"]

    return assets_df.to_dict(orient="records")
