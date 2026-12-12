from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from app.core.config import settings


# Create async database engine


engine = create_async_engine(settings.database_url)

# Create session factory

session_local = async_sessionmaker(engine, expire_on_commit=False)

# Database dependency

async def get_db():
    async with session_local() as session:
        yield session
    