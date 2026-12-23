from sqlalchemy import create_engine
from sqlalchemy.engine import make_url
from sqlalchemy.orm import sessionmaker
from backend.core.config import DATABASE_URL

# SQLAlchemy 2.1 maps plain "postgresql://" URLs to the psycopg (v3) driver.
# This project installs psycopg2-binary, so pin that driver when none is named.
_url = make_url(DATABASE_URL)
if _url.drivername == "postgresql":
    _url = _url.set(drivername="postgresql+psycopg2")

engine = create_engine(_url, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
