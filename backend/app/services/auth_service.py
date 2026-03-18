from dataclasses import dataclass

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import BadRequest, Unauthorized
from app.core.security import (
    create_access_token,
    verify_password,
)
from app.models.user import User
from app.schemas.user import UserCreate
from app.services import session_service, user_service


@dataclass
class AuthSession:
    access_token: str
    refresh_token: str
    user: User


async def register_user(db: AsyncSession, data: UserCreate) -> AuthSession:
    existing = await user_service.get_by_email(db, data.email)
    if existing:
        raise BadRequest("Email already registered")

    user = await user_service.create_user(db, data)
    session = await session_service.create_session(db, user)
    return AuthSession(
        access_token=create_access_token(user.id),
        refresh_token=session.refresh_token,
        user=user,
    )


async def authenticate_user(db: AsyncSession, email: str, password: str) -> AuthSession:
    user = await user_service.get_by_email(db, email)
    if not user or not verify_password(password, user.hashed_password):
        raise Unauthorized("Invalid email or password")
    if not user.is_active:
        raise Unauthorized("User account is disabled")

    session = await session_service.create_session(db, user)
    return AuthSession(
        access_token=create_access_token(user.id),
        refresh_token=session.refresh_token,
        user=user,
    )


async def refresh_user_session(
    db: AsyncSession,
    refresh_token: str,
) -> AuthSession:
    refresh_session = await session_service.get_active_session(db, refresh_token)
    if not refresh_session:
        raise Unauthorized("Invalid refresh token")

    user = await user_service.get_by_id(db, refresh_session.user_id)
    if not user or not user.is_active:
        raise Unauthorized("Invalid refresh token")

    await session_service.revoke_session(db, refresh_session)
    next_session = await session_service.create_session(db, user)
    return AuthSession(
        access_token=create_access_token(user.id),
        refresh_token=next_session.refresh_token,
        user=user,
    )


async def logout_user(
    db: AsyncSession,
    refresh_token: str | None,
) -> None:
    if not refresh_token:
        return
    refresh_session = await session_service.get_active_session(db, refresh_token)
    if refresh_session:
        await session_service.revoke_session(db, refresh_session)
