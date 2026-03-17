from uuid import UUID

import jwt
from fastapi import APIRouter

from app.api.deps import DbSession
from app.core.exceptions import Unauthorized
from app.core.security import create_access_token, create_refresh_token, decode_token
from app.schemas.auth import LoginRequest, RefreshTokenRequest, TokenResponse
from app.schemas.user import UserCreate
from app.services import auth_service, user_service

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=TokenResponse)
async def register(db: DbSession, data: UserCreate):
    return await auth_service.register_user(db, data)


@router.post("/login", response_model=TokenResponse)
async def login(db: DbSession, data: LoginRequest):
    return await auth_service.authenticate_user(db, data.email, data.password)


@router.post("/refresh", response_model=TokenResponse)
async def refresh(db: DbSession, data: RefreshTokenRequest):
    try:
        payload = decode_token(data.refresh_token)
        if payload.get("type") != "refresh":
            raise Unauthorized("Invalid token type")
        user_id = UUID(payload["sub"])
    except (jwt.InvalidTokenError, KeyError, ValueError) as e:
        raise Unauthorized("Invalid refresh token") from e

    user = await user_service.get_by_id(db, user_id)
    if not user or not user.is_active:
        raise Unauthorized("Invalid refresh token")

    return TokenResponse(
        access_token=create_access_token(user.id),
        refresh_token=create_refresh_token(user.id),
    )
