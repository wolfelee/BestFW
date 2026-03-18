from fastapi import APIRouter, Request, Response, status

from app.api.deps import DbSession
from app.core.config import get_settings
from app.core.security import clear_auth_cookies, set_auth_cookies
from app.schemas.auth import AuthResponse, LoginRequest
from app.schemas.user import UserCreate
from app.services import auth_service

router = APIRouter(prefix="/auth", tags=["auth"])
settings = get_settings()


@router.post(
    "/register",
    response_model=AuthResponse,
    status_code=status.HTTP_201_CREATED,
    operation_id="registerUser",
)
async def register(response: Response, db: DbSession, data: UserCreate):
    auth_session = await auth_service.register_user(db, data)
    await db.commit()
    set_auth_cookies(
        response,
        access_token=auth_session.access_token,
        refresh_token=auth_session.refresh_token,
    )
    return AuthResponse(user=auth_session.user)


@router.post("/login", response_model=AuthResponse, operation_id="loginUser")
async def login(response: Response, db: DbSession, data: LoginRequest):
    auth_session = await auth_service.authenticate_user(db, data.email, data.password)
    await db.commit()
    set_auth_cookies(
        response,
        access_token=auth_session.access_token,
        refresh_token=auth_session.refresh_token,
    )
    return AuthResponse(user=auth_session.user)


@router.post("/refresh", response_model=AuthResponse, operation_id="refreshSession")
async def refresh(request: Request, response: Response, db: DbSession):
    refresh_token = request.cookies.get(settings.REFRESH_COOKIE_NAME)
    auth_session = await auth_service.refresh_user_session(db, refresh_token or "")
    await db.commit()
    set_auth_cookies(
        response,
        access_token=auth_session.access_token,
        refresh_token=auth_session.refresh_token,
    )
    return AuthResponse(user=auth_session.user)


@router.post(
    "/logout",
    status_code=status.HTTP_204_NO_CONTENT,
    operation_id="logoutUser",
)
async def logout(request: Request, response: Response, db: DbSession):
    refresh_token = request.cookies.get(settings.REFRESH_COOKIE_NAME)
    await auth_service.logout_user(db, refresh_token)
    await db.commit()
    clear_auth_cookies(response)
