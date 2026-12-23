from sqlalchemy import create_engine, events
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
from models import *

SQLALCHEMT_DATABASE_URL = "sqlite:///./all.db"
engine = create_engine(SQLALCHEMT_DATABASE_URL)
SessionLocal = sessionmaker(autoflush = False, autocommit = False, bind = engine)

Base = declarative_base()

Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()