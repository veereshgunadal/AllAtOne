from pydantic import BaseModel, Field
from datetime import datetime


#1
class AccountPostRequest(BaseModel):
    #user_id : int
    account_name : str
    account_type : str	#CASH, BANK, UPI, CREDIT_CARD, OTHER
    opening_balance_paise : int = Field(default = 0)
    opening_date : datetime
    credit_limit_paise : int = Field(default = 0)

class AccountPatchRequest(BaseModel):
    is_active : bool =  Field(Default = True)

#2
class CategoriesPostRequest(BaseModel):
    user_id	: int
    category_name : str
    category_type : str  #INCOME or EXPENSE
    parent_category_id : int

class CategoriesPatchRequest(BaseModel):  
    is_active : bool =  Field(Default = True)

#3
class PaymentMethodPostRequest(BaseModel):
    user_id	: int
    method_name	: str
    method_type	: str	# CASH, UPI, CARD, BANK_TRANSFER, OTHER

class PaymentMethodPatchRequest(BaseModel):  
    is_active : bool =  Field(Default = True)

#5
class TransactionPostRequest(BaseModel):
    user_id : int
    account_id : int
    categories_id : int
    amount_paise : int
    transaction_type : str #	INCOME, EXPENSE, TRANSFER, REFUND, OPENING_BALANCE, ADJUSTMENT
    transaction_date : datetime
    description	: str | None
    reference_number : str | None
    payment_method_id : int
    notes : str
    status : str #	POSTED, VOIDED

class TransactionPatchRequest(BaseModel):
    pass

#7
class BudgetPostRequest(BaseModel):
    user_id : int
    categories_id	: int
    budget_amount_paise	: int = Field(Default = 0)
    period_type	: str | None #	MONTHLY, YEARLY, CUSTOM
    start_date : datetime
    end_date : datetime | None

class BudgetPatchRequest(BaseModel):
    pass
#8
class RecurringTransactionPostRequest(BaseModel):
    user_id	: int
    account_id : int
    categories_id	: int
    transaction_type : str	#INCOME or EXPENSE
    amount_paise : int = Field(Default = 0)
    frequency : str | None 	#DAILY, WEEKLY, MONTHLY, YEARLY
    description : str | None
    start_date : datetime
    next_due_date : datetime
    end_date : datetime | None

class RecurringTransactionPatchRequest(BaseModel):
    is_active : bool = Field(Default = True)