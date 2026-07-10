from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

from src.core.settings import DB_URL


engine = create_async_engine(DB_URL)
AsyncSessionLocal = async_sessionmaker(engine, expire_on_commit=False)