from sqlalchemy import Column, Integer, String, Boolean, Datetime, ForeignKey, relationship
from database import Base

from datetime import datetime

class FinancialAccounts(Base):
    __tablename__ = "financial_accounts"
    Column	Type	Rules
account_id	Integer	PK
user_id	Integer	FK → users
account_name	String(100)	Not null
account_type	String(30)	CASH, BANK, UPI, CREDIT_CARD, OTHER
institution_name	String(100)	Nullable
account_number_masked	String(30)	Nullable
opening_balance_paise	Integer	Default 0
opening_date	Date	Not null
credit_limit_paise	Integer	Nullable
is_active	Boolean	Default true
created_at	DateTime	Default UTC now
updated_at	DateTime	Auto update

class FinancialCategories(Base):
    __tablename__ = "financial_categories"
    Column	Type	Rules
category_id	Integer	PK
user_id	Integer	FK → users
category_name	String(100)	Not null
category_type	String(20)	INCOME or EXPENSE
parent_category_id	Integer	FK → finance_categories, nullable
is_active	Boolean	Default true
created_at	DateTime	Default UTC now

class PaymentMethods(Base):
    __tablename__ = "payment_methods"
    Column	Type	Rules
payment_method_id	Integer	PK
user_id	Integer	FK → users
method_name	String(50)	Not null
method_type	String(30)	CASH, UPI, CARD, BANK_TRANSFER, OTHER
is_active	Boolean	Default true

class FinancialTransactions(Base):
    __tablename__ = "financial_transactions"
    Column	Type	Rules
ledger_account_id	Integer	PK
user_id	Integer	FK → users
account_name	String(150)	Not null
account_class	String(20)	ASSET, LIABILITY, EQUITY, INCOME, EXPENSE
financial_account_id	Integer	FK → financial_accounts, nullable, unique
category_id	Integer	FK → finance_categories, nullable
is_system	Boolean	Default false
created_at	DateTime	Default UTC now

class LedgeEntries(base):
    __tablename__ = "ledger_entries"
    Column	Type	Rules
entry_id	Integer	PK
transaction_id	Integer	FK → finance_transactions
ledger_account_id	Integer	FK → ledger_accounts
debit_paise	Integer	Default 0
credit_paise	Integer	Default 0
created_at	DateTime	Default UTC now

class Budgets(Base):
    __tablename__ = "budgets"
    Column	Type	Rules
budget_id	Integer	PK
user_id	Integer	FK → users
category_id	Integer	FK → finance_categories
budget_amount_paise	Integer	Not null
period_type	String(20)	MONTHLY, YEARLY, CUSTOM
start_date	Date	Not null
end_date	Date	Nullable
created_at	DateTime	Default UTC now

class RecurringTransactions(Base):
    __tablename__ = "recurring_transactions"
    Column	Type	Rules
recurring_id	Integer	PK
user_id	Integer	FK → users
account_id	Integer	FK → financial_accounts
category_id	Integer	FK → finance_categories
transaction_type	String(20)	INCOME or EXPENSE
amount_paise	Integer	Not null
frequency	String(20)	DAILY, WEEKLY, MONTHLY, YEARLY
start_date	Date	Not null
next_due_date	Date	Not null
end_date	Date	Nullable
is_active	Boolean	Default true
created_at	DateTime	Default UTC now