from app.core.config import create_access_token

def test_create_portfolio(client,user):

    token = create_access_token(
        {"sub": str(user.id)}
    )

    response = client.post(
        "/InvestAI/portfolio",
        json= {"name": "portfolio name"},
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 201

    data = response.json()

    assert data["name"] == "portfolio name"
    assert data["id"] == user.id
    assert "id" in data

def test_get_portfolio(client,user):

    token = create_access_token(
        {"sub": str(user.id)}
    )

    response = client.get(
        "/InvestAI/portfolios",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    assert response.json() == []


