from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.dependencies.auth import get_current_user_by_id, get_db
from app.models import User, Portfolio
from app.schemas.portfolio import PortfolioCreate, PortfolioPublic

router = APIRouter()

@router.post(
    "/portfolios",
    tags=["portfolio"],
    response_model=PortfolioPublic,
    status_code=201
)
def create_portfolio(
        portfolio:PortfolioCreate,
        db:Session = Depends(get_db),
        current_user: User = Depends(get_current_user_by_id),
):

    new_portfolio = Portfolio(
        name=portfolio.name,
        user_id= current_user.id
    )

    db.add(new_portfolio)
    db.commit()
    db.refresh(new_portfolio)

    return new_portfolio

@router.get(
    "/portfolios",
    tags=["portfolio"],
    response_model=list[PortfolioPublic]
)
def get_portfolio(
        db:Session = Depends(get_db),
        current_user: User = Depends(get_current_user_by_id)
):

    portfolios = db.scalars(select(Portfolio).where(Portfolio.user_id == current_user.id)).all()

    return portfolios

@router.get(
    "/portfolio/{portfolio_id}",
    tags=["portfolio"],
    response_model=PortfolioPublic
)
def get_portfolio_by_id(
    portfolio_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user_by_id)
):
    portfolio = db.scalar(
        select(Portfolio).where(
            Portfolio.id == portfolio_id,
            Portfolio.user_id == current_user.id
        )
    )

    if portfolio is None:
        raise HTTPException(
            status_code=404,
            detail="Portfolio not found"
        )

    return portfolio



