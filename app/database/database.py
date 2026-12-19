from sqlalchemy import create_engine, events
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

SQLALCHEMT_DATABASE_URL = " all.db"
engine = create_engine(SQLALCHEMT_DATABASE_URL)
SessionLocal = sessionmaker(autoflush = False, autocommit = False, bind = engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()