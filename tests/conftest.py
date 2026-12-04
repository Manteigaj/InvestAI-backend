import pytest
from sqlalchemy import create_engine
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool
from app.db.base import Base
from app.dependencies.database import get_db
from app.main import app
from app.core.security import hash_password
from app.models import User, Portfolio

@pytest.fixture
def session():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    session = sessionmaker(bind=engine, expire_on_commit=False)
    Base.metadata.create_all(bind=engine)

    db = session()

    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)
        engine.dispose()

@pytest.fixture
def client(session : Session):
    def get_db_override():
        return session

    app.dependency_overrides[get_db] = get_db_override

    try:
        with TestClient(app) as test_client:
            yield test_client
    finally:
        app.dependency_overrides.clear()

@pytest.fixture
def user(session: Session):
    user = User(
        username="testuser",
        email="test@email.com",
        password=hash_password("12345")
    )

    session.add(user)
    session.commit()
    session.close()

    return user

@pytest.fixture
def portfolio(session: Session, user):
    portfolio = Portfolio(
        name="test portfolio",
        user_id=user.id
    )

    session.add(portfolio)
    session.commit()
    session.refresh(portfolio)

    return portfolio
