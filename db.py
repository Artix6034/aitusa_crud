from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

DATABASE_URL = "postgresql+psycopg2://postgres:pass@127.0.0.1:5433/app"
engine = create_engine(DATABASE_URL, echo = False)
SessionLocal = sessionmaker(bind = engine, autoflush=False, autocommit = False)

class Base(DeclarativeBase):
    pass

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


