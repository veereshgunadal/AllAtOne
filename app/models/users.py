from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, relationship
from database.database import Base

from datetime import datetime

class User(Base):
    __tablename__ = "users"
    user_id = Column(Integer, primary_key = True, nullable = False)
    username = Column(String, nullable = False)
    email = Column(String)
    password_hash = Column(String, nullable = False)
    is_active = Column(Boolean, default = True)
    created_at = Column(DateTime, default = datetime.now)
    updated_at = Column(DateTime, default = datetime.now)


class UserProfile(Base):
    __tablename__ = "user_profiles"
    profile_id = Column(Integer, primary_key = True, nullable = False)
    user_id = Column(Ingetger, ForeignKey("users.user_id"), nullable = False)
    full_name = Column(String, nullable = False)
    phone = Column(String)
    currency = Column(String, default = "INR")
    created_at = Column(DateTime, default = datetime.now)
    updated_at = Column(DateTime, default = datetime.now)