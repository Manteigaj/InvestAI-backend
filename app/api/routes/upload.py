from fastapi import APIRouter, Depends, HTTPException, File, UploadFile
from app.dependencies import get_current_user_by_id, get_db
from app.services.portfolio import price_calculate
from sqlalchemy.orm import Session
from app.services.read_file import read_xp_investment_portfolio
from dotenv import load_dotenv
from app.models.asset import Asset
router = APIRouter()

load_dotenv()

@router.post("/upload")
def upload(file: UploadFile = File(...), current_user=Depends(get_current_user_by_id), db:Session = Depends(get_db)):

    if not file.filename or not file.filename.lower().endswith(".xlsx"):
        raise HTTPException(status_code=400, detail="this file is not xlsx")

    try:
        assets = read_xp_investment_portfolio(file.file)

    except Exception:
        raise HTTPException(status_code=422, detail="Could not parse the Excel file")

    finally:
        file.file.close()

    if not assets:
        raise HTTPException(status_code=400, detail="the uploaded file is empty")

    assets = price_calculate(assets)


    return assets


