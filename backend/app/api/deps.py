from typing import Annotated
from uuid import UUID

import jwt
from fastapi import Depends, Request
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import get_settings
from app.core.exceptions import Unauthorized
from app.core.security import decode_token
from app.db.session import get_db
from app.models.user import User
from app.services import user_service

settings = get_settings()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login", auto_error=False)

DbSession = Annotated[AsyncSession, Depends(get_db)]


async def get_current_user(
    db: DbSession,
    request: Request,
    token: Annotated[str | None, Depends(oauth2_scheme)],
) -> User:
    access_token = token or request.cookies.get(settings.ACCESS_COOKIE_NAME)
    if not access_token:
        raise Unauthorized()
    try:
        payload = decode_token(access_token)
        if payload.get("type") != "access":
            raise Unauthorized("Invalid token type")
        user_id = UUID(payload["sub"])
    except (jwt.InvalidTokenError, KeyError, ValueError) as e:
        raise Unauthorized("Invalid token") from e

    user = await user_service.get_by_id(db, user_id)
    if not user:
        raise Unauthorized("User not found")
    if not user.is_active:
        raise Unauthorized("User account is disabled")
    return user


CurrentUser = Annotated[User, Depends(get_current_user)]
