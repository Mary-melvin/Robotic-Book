import os
from typing import AsyncGenerator
from sqlalchemy import create_engine
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get database URL from environment
DATABASE_URL = os.getenv("NEON_DATABASE_URL", "postgresql+asyncpg://user:password@localhost/dbname")

# Create async engine
engine = create_async_engine(
    DATABASE_URL,
    echo=False,  # Set to True for SQL query logging
    pool_pre_ping=True,  # Verify connections before use
    pool_size=5,  # Number of connection objects to maintain
    max_overflow=10,  # Additional connections beyond pool_size
)

# Create async session maker
AsyncSessionLocal = sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False
)


class DatabaseManager:
    """
    Utility class for managing database connections with Neon (PostgreSQL).
    """

    def __init__(self):
        self.engine = engine
        self.sessionmaker = AsyncSessionLocal

    async def get_session(self) -> AsyncSession:
        """
        Get a database session.

        Yields:
            AsyncSession: Database session
        """
        async with self.sessionmaker() as session:
            try:
                yield session
            finally:
                await session.close()

    async def health_check(self) -> bool:
        """
        Perform a health check on the database connection.

        Returns:
            bool: True if connection is healthy, False otherwise
        """
        try:
            async with self.sessionmaker() as session:
                # Execute a simple query to check connection
                result = await session.execute("SELECT 1")
                return result.scalar() == 1
        except Exception as e:
            print(f"Database health check failed: {e}")
            return False


# Global instance for use throughout the application
database_manager = DatabaseManager()


# Dependency for FastAPI to get database session
async def get_db_session() -> AsyncGenerator[AsyncSession, None]:
    """
    FastAPI dependency to get database session.

    Yields:
        AsyncSession: Database session
    """
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()