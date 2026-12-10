from collections.abc import AsyncGenerator, Generator

from sqlalchemy import Engine, create_engine
from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from sqlalchemy.orm import Session, sessionmaker

from adapters.settings.settings import settings

database_settings = settings.DATABASE_SETTINGS

async_engine: AsyncEngine = create_async_engine(
    database_settings.DATABASE_URL_ASYNC,
    pool_size=database_settings.DB_POOL_SIZE,
    max_overflow=database_settings.DB_MAX_OVERFLOW,
    pool_pre_ping=True,
)

sync_engine: Engine = create_engine(
    database_settings.DATABASE_URL_SYNC,
    pool_size=database_settings.DB_POOL_SIZE,
    max_overflow=database_settings.DB_MAX_OVERFLOW,
    pool_pre_ping=True,
)

AsyncSessionLocal: async_sessionmaker[AsyncSession] = async_sessionmaker(
    bind=async_engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autoflush=False,
)

SyncSessionLocal: sessionmaker[Session] = sessionmaker(
    bind=sync_engine,
    class_=Session,
    expire_on_commit=False,
    autoflush=False,
)


async def get_async_session() -> AsyncGenerator[AsyncSession, None]:
    async with AsyncSessionLocal() as session:
        try:
            yield session
        except Exception:
            await session.rollback()
            raise


def get_sync_session() -> Generator[Session, None, None]:
    with SyncSessionLocal() as session:
        try:
            yield session
        except Exception:
            session.rollback()
            raise
