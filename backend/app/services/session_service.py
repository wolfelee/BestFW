from dataclasses import dataclass
from datetime import UTC, datetime, timedelta

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import get_settings
from app.core.security import create_refresh_token, hash_token
from app.models.refresh_session import RefreshSession
from app.models.user import User

settings = get_settings()


@dataclass
class RefreshSessionBundle:
    refresh_session: RefreshSession
    refresh_token: str


def utcnow() -> datetime:
    return datetime.now(UTC).replace(tzinfo=None)


async def create_session(
    db: AsyncSession,
    user: User,
) -> RefreshSessionBundle:
    refresh_token = create_refresh_token(user.id)
    refresh_session = RefreshSession(
        user_id=user.id,
        token_hash=hash_token(refresh_token),
        expires_at=utcnow() + timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS),
    )
    db.add(refresh_session)
    await db.flush()
    await db.refresh(refresh_session)
    return RefreshSessionBundle(
        refresh_session=refresh_session,
        refresh_token=refresh_token,
    )


async def get_active_session(
    db: AsyncSession,
    refresh_token: str,
) -> RefreshSession | None:
    result = await db.execute(
        select(RefreshSession).where(
            RefreshSession.token_hash == hash_token(refresh_token)
        )
    )
    refresh_session = result.scalar_one_or_none()
    if not refresh_session:
        return None
    if refresh_session.revoked_at is not None:
        return None
    if refresh_session.expires_at <= utcnow():
        refresh_session.revoked_at = utcnow()
        await db.flush()
        return None
    return refresh_session


async def revoke_session(
    db: AsyncSession,
    refresh_session: RefreshSession,
) -> None:
    if refresh_session.revoked_at is None:
        refresh_session.revoked_at = utcnow()
        await db.flush()
