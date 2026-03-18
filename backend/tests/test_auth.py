import pytest
from httpx import AsyncClient

from app.core.config import get_settings

settings = get_settings()


@pytest.mark.asyncio
async def test_register(client: AsyncClient, test_user_data: dict):
    response = await client.post("/api/v1/auth/register", json=test_user_data)
    assert response.status_code == 201
    data = response.json()
    assert data["user"]["email"] == test_user_data["email"]
    assert client.cookies.get(settings.ACCESS_COOKIE_NAME)
    assert client.cookies.get(settings.REFRESH_COOKIE_NAME)


@pytest.mark.asyncio
async def test_register_duplicate_email(client: AsyncClient, test_user_data: dict):
    await client.post("/api/v1/auth/register", json=test_user_data)
    response = await client.post("/api/v1/auth/register", json=test_user_data)
    assert response.status_code == 400


@pytest.mark.asyncio
async def test_login(client: AsyncClient, test_user_data: dict):
    await client.post("/api/v1/auth/register", json=test_user_data)
    response = await client.post(
        "/api/v1/auth/login",
        json={"email": test_user_data["email"], "password": test_user_data["password"]},
    )
    assert response.status_code == 200
    assert response.json()["user"]["email"] == test_user_data["email"]
    assert client.cookies.get(settings.ACCESS_COOKIE_NAME)


@pytest.mark.asyncio
async def test_login_wrong_password(client: AsyncClient, test_user_data: dict):
    await client.post("/api/v1/auth/register", json=test_user_data)
    response = await client.post(
        "/api/v1/auth/login",
        json={"email": test_user_data["email"], "password": "wrong"},
    )
    assert response.status_code == 401


@pytest.mark.asyncio
async def test_refresh_token(client: AsyncClient, test_user_data: dict):
    await client.post("/api/v1/auth/register", json=test_user_data)
    first_refresh_token = client.cookies.get(settings.REFRESH_COOKIE_NAME)
    response = await client.post("/api/v1/auth/refresh")
    assert response.status_code == 200
    assert response.json()["user"]["email"] == test_user_data["email"]
    assert client.cookies.get(settings.REFRESH_COOKIE_NAME) != first_refresh_token


@pytest.mark.asyncio
async def test_get_me(client: AsyncClient, test_user_data: dict):
    await client.post("/api/v1/auth/register", json=test_user_data)
    response = await client.get("/api/v1/users/me")
    assert response.status_code == 200
    data = response.json()
    assert data["email"] == test_user_data["email"]
    assert data["full_name"] == test_user_data["full_name"]


@pytest.mark.asyncio
async def test_update_me(client: AsyncClient, test_user_data: dict):
    await client.post("/api/v1/auth/register", json=test_user_data)
    response = await client.patch(
        "/api/v1/users/me",
        json={"full_name": "Updated Name"},
    )
    assert response.status_code == 200
    assert response.json()["full_name"] == "Updated Name"


@pytest.mark.asyncio
async def test_get_me_unauthorized(client: AsyncClient):
    response = await client.get("/api/v1/users/me")
    assert response.status_code == 401


@pytest.mark.asyncio
async def test_logout_revokes_refresh_session(
    client: AsyncClient, test_user_data: dict
):
    await client.post("/api/v1/auth/register", json=test_user_data)

    response = await client.post("/api/v1/auth/logout")
    assert response.status_code == 204
    assert client.cookies.get(settings.ACCESS_COOKIE_NAME) is None
    assert client.cookies.get(settings.REFRESH_COOKIE_NAME) is None

    refresh_response = await client.post("/api/v1/auth/refresh")
    assert refresh_response.status_code == 401
