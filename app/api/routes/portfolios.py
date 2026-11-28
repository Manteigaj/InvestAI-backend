from fastapi import APIRouter, Depends
from app.dependencies.auth import get_current_user_by_id
from app.models.user import User

router = APIRouter()

@router.get("/portfolio")
def get_portfolio(current_user: User = Depends(get_current_user_by_id)):

    return {
        "user_id": current_user.id,
        "email": current_user.email
    }