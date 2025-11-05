import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base


DATABASE_URL = os.environ.get(
    "DATABASE_URL",
    "postgresql://postgres:aZuoXWReNdzsZXBylAbrEinmOvwiylcj@switchyard.proxy.rlwy.net:55099/railway",
)

connect_args = {}
if DATABASE_URL.startswith("sqlite"):
    # allow SQLite to be used in single-threaded dev server
    connect_args = {"check_same_thread": False}

# Create engine
engine = create_engine(DATABASE_URL, echo=bool(os.environ.get("SQL_ECHO", False)), connect_args=connect_args)

# Session for queries
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base for ORM models
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
