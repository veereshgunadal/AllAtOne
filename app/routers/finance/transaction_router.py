from fastapi import FastAPI, APIRouter, Depends, HTTPException, status
from schemas.finance import TransactionPostRequest, TransactionPatchRequest
from services.finance.transaction_service import TransactionService
from database.database import get_db
from sqlalchemy.orm import Session

transaction = APIRouter()

@transaction.post("/transaction")
def create_transaction(request : TransactionPostRequest, db : Session = Depends(get_db)):
    user_id = request.user_id
    account_id = request.account_id
    categories_id = request.categories_id
    amount_paise = request.amount_paise
    transaction_type = request.transaction_type  #	INCOME, EXPENSE, TRANSFER, REFUND, OPENING_BALANCE, ADJUSTMENT
    transaction_date = request.transaction_date
    description	= request.description
    reference_number = request.reference_number
    payment_method_id = request.payment_method_id
    notes = request.notes
    status = request.status
    service = TransactionService(db)
    transaction = service.create_transaction(user_id, account_id, categories_id, amount_paise, transaction_type, transaction_date, description, reference_number, payment_method_id, notes, status)
    # please add error http
    return transaction

@transaction.get("/transaction")
def retrieve_all_transaction(db : Session = Depends(get_db)):
    service = TransactionService(db)
    transaction = service.retrieve_all_transaction()
    return transaction

@transaction.put("/transaction/{transaction_id}")
def update_transaction(transaction_id : int, request : TransactionPatchRequest, db : Session = Depends(get_db)):
    service = TransactionService(db)
    transaction = service.update_transaction(transaction_id)
    return transaction

@transaction.delete("/transaction/{transaction_id}")
def remove_transaction(transaction_id : int, db : Session = Depends(get_db)):
    service = TransactionService(db)
    transaction = service.remove_transaction(transaction_id)
    return transaction