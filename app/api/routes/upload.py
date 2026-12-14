from dotenv import load_dotenv
from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.dependencies import get_current_user_by_id, get_db
from app.exceptions.portfolio import InvalidPortfolioFileError
from app.models import Portfolio
from app.parsers.xp_portfolio_parser import parse_xp_investment_portfolio
from app.services.calculate_price_service import (
    calculate_portfolio_prices,
    price_calculate,
)
from app.services.save_asset_service import save_assets

router = APIRouter()

load_dotenv()


@router.post("/portfolio/{portfolio_id}/upload")
def upload(
    portfolio_id: int,
    file: UploadFile = File(...),
    current_user=Depends(get_current_user_by_id),
    db: Session = Depends(get_db),
):

    if not file.filename or not file.filename.lower().endswith(".xlsx"):
        raise HTTPException(status_code=400, detail="this file is not xlsx")

    portfolio = db.scalar(
        select(Portfolio).where(
            Portfolio.id == portfolio_id, Portfolio.user_id == current_user.id
        )
    )

    if portfolio is None:
        raise HTTPException(status_code=404, detail="portfolio not found")

    try:
        assets = parse_xp_investment_portfolio(file.file)

    except InvalidPortfolioFileError as error:
        raise HTTPException(
            status_code=422,
            detail=str(error),
        ) from error

    finally:
        file.file.close()

    if not assets:
        raise HTTPException(status_code=400, detail="the uploaded file is empty")

    assets = price_calculate(assets)

    assets = calculate_portfolio_prices(assets)

    save_assets(assets, portfolio_id, db)

    return {"message": "portfolio upload successful", "portfolio_id": portfolio_id}
