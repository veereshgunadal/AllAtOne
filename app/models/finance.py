from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship

from database.database import Base

from datetime import datetime

#1
class AccountModel(Base):
    __tablename__ = "accounts"
    account_id = Column(Integer, primary_key = True, nullable = False)
    user_id	= Column(Integer, ForeignKey("users.user_id"), nullable = False)
    account_name = Column(String, nullable = False)
    account_type = Column(String, nullable = False)	#CASH, BANK, UPI, CREDIT_CARD, OTHER
    opening_balance_paise = Column(Integer, default = 0)
    opening_date = Column(DateTime)
    credit_limit_paise = Column(Integer, default = 0)
    is_active =	Column(Boolean,	default = True)
    created_at = Column(DateTime, default = datetime.now)
    updated_at = Column(DateTime, default = datetime.now)

    user = relationship("UserModel", back_populates = "accounts")
    ledger_accounts = relationship("LedgerAccountModel", back_populates = "account")
    recurring_transactions = relationship("RecurringTransactionModel", back_populates = "account")

    transactions = relationship("TransactionModel", back_populates="account")
    

#2
class CategoriesModel(Base):
    __tablename__ = "categories"
    categories_id	= Column(Integer, primary_key = True, nullable = False)
    user_id	= Column(Integer, ForeignKey("users.user_id"), nullable = False)
    category_name = Column(String, nullable = False)
    category_type = Column(String, nullable = False)  #INCOME or EXPENSE
    parent_category_id = Column(Integer, ForeignKey("categories.categories_id"), nullable = False)
    is_active =	Column(Boolean,	default = True)
    created_at = Column(DateTime, default = datetime.now)

    user = relationship("UserModel", back_populates="categories")

    parent_category = relationship("CategoriesModel",remote_side="CategoriesModel.categories_id",back_populates="subcategories")

    subcategories = relationship("CategoriesModel",back_populates="parent_category")

    ledger_accounts = relationship("LedgerAccountModel", back_populates="categories")
    recurring_transactions = relationship("RecurringTransactionModel", back_populates="categories")
    budget = relationship("BudgetModel", back_populates="categories")

    transactions = relationship("TransactionModel", back_populates="categories")

#3
class PaymentMethodModel(Base):
    __tablename__ = "paymentmethods"
    payment_method_id = Column(Integer, primary_key = True, nullable = False)
    user_id	= Column(Integer, ForeignKey("users.user_id"), nullable = False)
    method_name	= Column(String, nullable = False)
    method_type	= Column(String, nullable = False)	# CASH, UPI, CARD, BANK_TRANSFER, OTHER
    is_active =	Column(Boolean,	default = True)

    user = relationship("UserModel", back_populates = "paymentmethods")
    transactions = relationship("TransactionModel", back_populates = "paymentmethods")

#4
class LedgerAccountModel(Base):
    __tablename__ = "ledger_accounts"
    ledger_account_id = Column(Integer, primary_key = True, nullable = False)
    user_id	= Column(Integer, ForeignKey("users.user_id"), nullable = False)
    account_name = Column(String, nullable = False)
    account_type = Column(String, nullable = False)
    account_class = Column(String, nullable = False) #	ASSET, LIABILITY, EQUITY, INCOME, EXPENSE
    account_id = Column(Integer, ForeignKey("accounts.account_id"), unique = True)
    categories_id	= Column(Integer, ForeignKey("categories.categories_id"))
    is_system =	Column(Boolean,	default = False)
    created_at = Column(DateTime, default = datetime.now)

    user = relationship("UserModel", back_populates = "ledger_accounts")
    account = relationship("AccountModel", back_populates = "ledger_accounts")
    categories = relationship("CategoriesModel", back_populates = "ledger_accounts")
    ledger_entries = relationship("LedgerEntriesModel",back_populates="ledger_account")

#5
class TransactionModel(Base):
    __tablename__ = "transactions"
    transaction_id = Column(Integer, primary_key = True, nullable = False)
    user_id	= Column(Integer, ForeignKey("users.user_id"), nullable = False)
    account_id	= Column(Integer, ForeignKey("accounts.account_id"))
    categories_id = Column(Integer, ForeignKey("categories.categories_id"))
    amount_paise = Column(Integer, nullable = False)
    transaction_type = Column(String, nullable = False) #	INCOME, EXPENSE, TRANSFER, REFUND, OPENING_BALANCE, ADJUSTMENT
    transaction_date = Column(DateTime)
    description	= Column(String)
    reference_number = Column(String)
    payment_method_id =	Column(Integer, ForeignKey("paymentmethods.payment_method_id"), nullable = False)
    notes = Column(Text)
    status = Column(String(20)) #	POSTED, VOIDED
    created_at = Column(DateTime, default = datetime.now)
    updated_at = Column(DateTime, default = datetime.now)

    user = relationship("UserModel", back_populates = "transactions")
    account = relationship("AccountModel", back_populates = "transactions")
    categories = relationship("CategoriesModel", back_populates = "transactions")
    paymentmethods = relationship("PaymentMethodModel", back_populates = "transactions")
    ledger_entries = relationship("LedgerEntriesModel",back_populates="transaction")

#6
class LedgerEntriesModel(Base):
    __tablename__ = "ledger_entries"
    entry_id = Column(Integer, primary_key = True, nullable = False)
    transaction_id = Column(Integer, ForeignKey("transactions.transaction_id"), nullable = False)
    ledger_account_id = Column(Integer, ForeignKey("ledger_accounts.ledger_account_id"), nullable = False)
    debit_paise	= Column(Integer, default = 0)
    credit_paise = Column(Integer, default = 0)
    created_at = Column(DateTime, default = datetime.now)

    transaction = relationship("TransactionModel", back_populates = "ledger_entries")
    ledger_account = relationship("LedgerAccountModel", back_populates = "ledger_entries")
#7
class BudgetModel(Base):
    __tablename__ = "budgets"
    budget_id = Column(Integer, primary_key = True, nullable = False)
    user_id	= Column(Integer, ForeignKey("users.user_id"), nullable = False)
    categories_id	= Column(Integer, ForeignKey("categories.categories_id"), nullable = False)
    budget_amount_paise	= Column(Integer, default = 0)
    period_type	= Column(String)	#MONTHLY, YEARLY, CUSTOM
    start_date	= Column(DateTime, nullable = False)
    end_date = 	Column(DateTime)
    created_at = Column(DateTime, default = datetime.now)

    user = relationship("UserModel", back_populates = "budgets")
    categories = relationship("CategoriesModel", back_populates = "budget")

#8
class RecurringTransactionModel(Base):
    __tablename__ = "recurring_transactions"
    recurring_id = Column(Integer, primary_key = True, nullable = False)
    user_id	= Column(Integer, ForeignKey("users.user_id"), nullable = False)
    account_id = Column(Integer, ForeignKey("accounts.account_id"), nullable = False)
    categories_id	= Column(Integer, ForeignKey("categories.categories_id"), nullable = False)
    transaction_type = Column(String, nullable = False)	#INCOME or EXPENSE
    amount_paise = Column(Integer, default = 0)
    frequency =	Column(String)	#DAILY, WEEKLY, MONTHLY, YEARLY
    description = Column(String)
    start_date = Column(DateTime, nullable = False)
    next_due_date =	Column(DateTime, nullable = False)
    end_date = Column(DateTime)
    is_active = Column(Boolean, default = True)
    created_at = Column(DateTime, default = datetime.now)

    user = relationship("UserModel", back_populates = "recurring_transactions")
    account = relationship("AccountModel", back_populates = "recurring_transactions")
    categories = relationship("CategoriesModel", back_populates = "recurring_transactions")