from fastapi import APIRouter, Depends, HTTPException, File, UploadFile
from app.dependencies import get_current_user_by_id, get_db
from app.services.portfolio import price_calculate
from sqlalchemy.orm import Session
from app.services.read_file import read_xp_investment_portfolio
from dotenv import load_dotenv
from app.models import Portfolio
from sqlalchemy import select
from app.services.asset_service import save_assets
router = APIRouter()

load_dotenv()

@router.post("/portfolio/{portfolio_id}/upload")
def upload(
        portfolio_id: int,
        file: UploadFile = File(...),
        current_user=Depends(get_current_user_by_id),
        db:Session = Depends(get_db)
):

    if not file.filename or not file.filename.lower().endswith(".xlsx"):
        raise HTTPException(status_code=400, detail="this file is not xlsx")

    portfolio = db.scalar(
        select(Portfolio).where(
            Portfolio.id == portfolio_id,
            Portfolio.user_id == current_user.id)
    )

    if portfolio is None:
        raise HTTPException(status_code=404, detail="portfolio not found")

    try:
        assets = read_xp_investment_portfolio(file.file)

    except Exception:
        raise HTTPException(status_code=422, detail="Could not parse the Excel file")

    finally:
        file.file.close()

    if not assets:
        raise HTTPException(status_code=400, detail="the uploaded file is empty")

    assets = price_calculate(assets)

    save_assets(assets, portfolio_id, db)

    return {
        "message": "portfolio upload successful",
        "portfolio_id": portfolio_id
    }


