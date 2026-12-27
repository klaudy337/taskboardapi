from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

DATABASE_URL = 'sqlite+aiosqlite:///./database.db'

engine = create_async_engine(DATABASE_URL)

Session = async_sessionmaker(engine)

async def get_session():
    async with Session() as session:
        yield session