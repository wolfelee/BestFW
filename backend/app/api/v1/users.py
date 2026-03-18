from fastapi import APIRouter

from app.api.deps import CurrentUser, DbSession
from app.schemas.user import UserRead, UserUpdate
from app.services import user_service

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/me", response_model=UserRead, operation_id="getCurrentUser")
async def get_me(current_user: CurrentUser):
    return current_user


@router.patch("/me", response_model=UserRead, operation_id="updateCurrentUser")
async def update_me(
    db: DbSession,
    current_user: CurrentUser,
    data: UserUpdate,
):
    user = await user_service.update_user(db, current_user, data)
    await db.commit()
    return user
