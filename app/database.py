from sqlmodel import create_engine, Session
from app.core.config import settings
from sqlalchemy.exc import OperationalError

# Database engine used across the app. Try configured DB, else fallback to sqlite.
DATABASE_URL = settings.DATABASE_URL

# If a DATABASE_URL is provided, try to use it; if connection fails, fallback to sqlite.
def _create_engine_with_fallback():
    if not DATABASE_URL:
        fallback = settings.DEV_DATABASE_URL
        print("No DATABASE_URL set — using fallback SQLite:", fallback)
        return create_engine(
            fallback,
            echo=True,
            pool_pre_ping=True,
            pool_recycle=3600,
        )

    try:
        engine = create_engine(
            DATABASE_URL,
            echo=True,
            pool_pre_ping=True,      # Verify connections are alive before using
            pool_recycle=3600,       # Recycle connections after 1 hour
            pool_size=5,             # Maximum number of permanent connections
            max_overflow=10,         # Maximum overflow connections
            pool_timeout=30,         # Timeout for getting connection from pool
        )
        # Try a quick connect to detect DNS/connection issues early
        with engine.connect() as conn:
            pass
        return engine
    except OperationalError as e:
        print("WARNING: Could not connect to DATABASE_URL, falling back to DEV_DATABASE_URL. Error:", e)
        fallback = settings.DEV_DATABASE_URL
        return create_engine(
            fallback,
            echo=True,
            pool_pre_ping=True,
            pool_recycle=3600,
        )


engine = _create_engine_with_fallback()


def get_session():
    with Session(engine) as session:
        yield session
