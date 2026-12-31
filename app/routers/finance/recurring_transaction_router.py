from fastapi import FastAPI, APIRouter, Depends, HTTPException, status
from schemas.finance import RecurringTransactionPostRequest, RecurringTransactionPatchRequest
from services.finance.recurring_transaction_service import RecurringTransactionService
from database.database import get_db
from sqlalchemy.orm import Session

recurring_transaction = APIRouter()

@recurring_transaction.post("/recurring_transaction")
def create_recurring_transaction(request : RecurringTransactionPostRequest, db : Session = Depends(get_db)):
    user_id	= request.user_id
    account_id = request.account_id
    categories_id	= request.categories_id
    transaction_type = request.transaction_type 	#INCOME or EXPENSE
    amount_paise = request.amount_paise 
    frequency = request.frequency	#DAILY, WEEKLY, MONTHLY, YEARLY
    description = request.description
    start_date = request.start_date
    next_due_date = request.next_due_date
    end_date = request.end_date
    service = RecurringTransactionService(db)
    recurring_transaction = service.create_recurring_transaction(user_id, account_id, categories_id, transaction_type, amount_paise, frequency, description, start_date, next_due_date, end_date)
    # please add error http
    return recurring_transaction

@recurring_transaction.get("/recurring_transaction")
def retrieve_all_recurring_transaction(db : Session = Depends(get_db)):
    service = RecurringTransactionService(db)
    recurring_transaction = service.retrieve_all_recurring_transaction()
    return recurring_transaction

@recurring_transaction.put("/recurring_transaction/{recurring_transaction_id}")
def update_recurring_transaction(recurring_transaction_id : int, request : RecurringTransactionPatchRequest, db : Session = Depends(get_db)):
    is_active = request.is_active
    service = RecurringTransactionService(db)
    recurring_transaction = service.recurring_transaction(recurring_transaction_id, is_active)
    return recurring_transaction

@recurring_transaction.delete("/recurring_transaction/{recurring_transaction_id}")
def remove_recurring_transaction(recurring_transaction_id : int, db : Session = Depends(get_db)):
    service = RecurringTransactionService(db)
    recurring_transaction = service.remove_recurring_transaction(recurring_transaction_id)
    return recurring_transaction