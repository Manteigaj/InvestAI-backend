import os
from datetime import UTC, datetime, timedelta
from typing import Any

import jwt
from dotenv import load_dotenv

load_dotenv()

SECRET_KEY = os.getenv("JWT_SECRET_KEY")
ALGORITHM: str = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60

data = {
    "email": "test@gmail.com",
}


def test_verify_access_token():

    to_encode: dict[str, Any] = data.copy()

    expire = datetime.now(UTC) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

    to_encode.update({"exp": expire})

    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

    verify_jwt = jwt.decode(encoded_jwt, SECRET_KEY, algorithms=[ALGORITHM])

    assert to_encode["email"] == verify_jwt["email"]

    assert int(to_encode["exp"].timestamp()) == verify_jwt["exp"]
