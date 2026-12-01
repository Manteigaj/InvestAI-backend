from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi import Depends, HTTPException
from app.models.user import User

from app.core.security import verify_access_token
from sqlalchemy.orm import Session
from app.dependencies.database import get_db

security = HTTPBearer()

def get_current_user_by_id(credentials:HTTPAuthorizationCredentials = Depends(security), db:Session = Depends(get_db)):

    token = credentials.credentials

    payload = verify_access_token(token)

    print(payload)

    if payload is None:
        raise HTTPException(status_code=401, datail="invalid or expired token")

    user_id = payload.get("sub")

    if user_id is None:
        raise HTTPException(status_code=401,detail="Invalid token payload")

    user = db.query(User).filter(User.id == int(user_id)).first()

    if user is None:
        raise HTTPException(status_code=401, detail="User not found")


    return user