from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
import config

class DatabaseService:

    def __init__(self):
        database_url = (
            f"mysql+asyncmy://{config.DB_USER}:"
            f"{config.DB_PASSWORD}@{config.DB_HOST}:"
            f"{config.DB_PORT}/{config.DB_NAME}"
        )

        self._engine = create_async_engine(
            database_url,
            echo=True
        )

        self._session_factory = async_sessionmaker(
            bind=self._engine,
            expire_on_commit=False
        )

    def get_session(self):
        return self._session_factory()

    async def close(self):
        await self._engine.dispose()