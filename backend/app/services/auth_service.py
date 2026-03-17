from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import BadRequest, Unauthorized
from app.core.security import (
    create_access_token,
    create_refresh_token,
    verify_password,
)
from app.schemas.auth import TokenResponse
from app.schemas.user import UserCreate
from app.services import user_service


async def register_user(db: AsyncSession, data: UserCreate) -> TokenResponse:
    existing = await user_service.get_by_email(db, data.email)
    if existing:
        raise BadRequest("Email already registered")

    user = await user_service.create_user(db, data)
    return TokenResponse(
        access_token=create_access_token(user.id),
        refresh_token=create_refresh_token(user.id),
    )


async def authenticate_user(
    db: AsyncSession, email: str, password: str
) -> TokenResponse:
    user = await user_service.get_by_email(db, email)
    if not user or not verify_password(password, user.hashed_password):
        raise Unauthorized("Invalid email or password")
    if not user.is_active:
        raise Unauthorized("User account is disabled")

    return TokenResponse(
        access_token=create_access_token(user.id),
        refresh_token=create_refresh_token(user.id),
    )
