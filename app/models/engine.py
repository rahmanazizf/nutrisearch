# from sqlmodel import create_async_engine, AsyncSession
from app.core.setting import setting
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy.ext.asyncio.session import AsyncSession



engine = create_async_engine(url=setting.DATABASE_URL)

async def get_db():
    async with AsyncSession(bind=engine) as db:
        yield db