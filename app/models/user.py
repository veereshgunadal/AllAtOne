from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from database.database import Base


from datetime import datetime

class UserModel(Base):
    __tablename__ = "users"
    user_id = Column(Integer, primary_key = True, nullable = False)
    username = Column(String, nullable = False)
    email = Column(String)
    password_hash = Column(String, nullable = False)
    is_active = Column(Boolean, default = True)
    created_at = Column(DateTime, default = datetime.now)
    updated_at = Column(DateTime, default = datetime.now)

    accounts = relationship("AccountModel", back_populates="user")
    categories = relationship("CategoriesModel", back_populates="user")
    paymentmethods = relationship("PaymentMethodModel", back_populates="user")
    ledger_accounts = relationship("LedgerAccountModel", back_populates = "user")
    transactions = relationship("TransactionModel", back_populates = "user")
    budgets = relationship("BudgetModel", back_populates = "user")
    recurring_transactions = relationship("RecurringTransactionModel", back_populates = "user")
    user_profiles = relationship("UserProfileModel",back_populates="user",uselist=False)

class UserProfileModel(Base):
    __tablename__ = "user_profiles"
    profile_id = Column(Integer, primary_key = True, nullable = False)
    user_id = Column(Integer, ForeignKey("users.user_id"), nullable = False)
    full_name = Column(String, nullable = False)
    phone = Column(String)
    currency = Column(String, default = "INR")
    created_at = Column(DateTime, default = datetime.now)
    updated_at = Column(DateTime, default = datetime.now)

    user = relationship("UserModel", back_populates = "user_profiles")