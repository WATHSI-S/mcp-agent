"""Test fixtures for mcp-agent eval suite."""

import os
import tempfile

import pytest
import pytest_asyncio

# Set test database before any imports that touch config
os.environ["DATABASE_URL"] = "sqlite+aiosqlite:///test_calendar.db"


@pytest.fixture(autouse=True)
def reset_config():
    """Ensure test database is used."""
    from app.config import settings
    settings.database_url = "sqlite+aiosqlite:///test_calendar.db"


@pytest_asyncio.fixture(autouse=True)
async def reset_calendar_db():
    """Recreate calendar table before each test for isolation."""
    from app.db.database import init_db, engine
    from app.tools.calendar import Base

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)

    yield

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
