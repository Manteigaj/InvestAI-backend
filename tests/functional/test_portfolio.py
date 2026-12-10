from app.core.config import create_access_token
from app.models.portfolio import Portfolio


def test_create_portfolio(client, user):

    token = create_access_token({"sub": str(user.id)})

    response = client.post(
        "/InvestAI/portfolios",
        json={"name": "portfolio name"},
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 201

    data = response.json()

    assert data["name"] == "portfolio name"
    assert data["id"] == user.id
    assert "id" in data


def test_get_portfolio(client, user):

    token = create_access_token({"sub": str(user.id)})

    response = client.get(
        "/InvestAI/portfolios", headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    assert response.json() == []


def test_update_portfolio(client, portfolio, user):

    token = create_access_token({"sub": str(user.id)})

    response = client.patch(
        f"/InvestAI/portfolio/{portfolio.id}",
        headers={"Authorization": f"Bearer {token}"},
        json={"name": "new portfolio name"},
    )

    print("Portfolio ID:", portfolio.id)
    print("Response:", response.status_code)
    print("Detail:", response.json())

    assert response.status_code == 200
    assert response.json()["name"] == "new portfolio name"


def test_delete_portfolio(client, portfolio, session, user):
    token = create_access_token({"sub": str(user.id)})

    response = client.delete(
        f"/InvestAI/portfolio/{portfolio.id}",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 204

    deleted_portfolio = session.get(Portfolio, portfolio.id)

    assert deleted_portfolio is None
