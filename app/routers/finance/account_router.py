from fastapi import FastAPI, APIRouter, Depends, HTTPException, status
from services.finance.account_service import AccountService
from schemas.finance import AccountPostRequest, AccountPatchRequest
from sqlalchemy.orm import Session
from database.database import get_db
from security_dependancy import get_authenticated_user

account = APIRouter()

@account.post("/account")
def create_account(request : AccountPostRequest, db : Session = Depends(get_db), user_id : int = Depends(get_authenticated_user)):
    user_id = user_id
    print(user_id)
    account_name = request.account_name
    account_type = request.account_type 	#CASH, BANK, UPI, CREDIT_CARD, OTHER
    opening_balance_paise = request.opening_balance_paise
    opening_date = request.opening_date
    credit_limit_paise = request.credit_limit_paise
    service = AccountService(db)
    account = service.create_account(user_id, account_name, account_type, opening_balance_paise, opening_date, credit_limit_paise)
    # please add error http scenario
    return account

@account.get("/account")
def retrieve_all_account(db : Session = Depends(get_db)):
    service = AccountService(db)
    account = service.retrieve_all_account()
    # please add error http scenario
    return account

@account.get("/account/{account_id}")
def retrieve_account(account_id : int, db : Session = Depends(get_db)):
    service = AccountService(db)
    account = service.retrieve_account(account_id)
    # please add error http scenario
    return account

@account.put("/account/{account_id}")
def update_account(request : AccountPatchRequest, db : Session = Depends(get_db)):
    is_active = request.is_active
    service = AccountService(db)
    account = service.update_account(account_id, is_active)
    # please add error http scenario
    return account

@account.delete("/account/{account_id}", status_code = status.HTTP_204_NO_CONTENT)
def remove_account(account_id : int, db : Session = Depends(get_db)):
    service = AccountService(db)
    account = service.remove_account(account_id)
    # please add error http scenario
    