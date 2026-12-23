from fastapi import FastAPI, APIRouter, Depends, HTTPException, status
from schemas.finance import PaymentMethodPostRequest, PaymentMethodPatchRequest
from services.finance.payment_method_service import PaymentMethodService

from database.database import get_db
from sqlalchemy.orm import Session

payment_method = APIRouter()

@payment_method.post("/payment_method")
def create_payment_method(request : PaymentMethodPostRequest, db : Session = Depends(get_db)):
    user_id	= request.user_id
    method_name	= request.method_name
    method_type	= request.method_type
    service = PaymentMethodService(db)
    payment_method = service.create_payment_method(user_id, method_name, method_type)
    # please add error http
    return payment_method

@payment_method.get("/payment_method")
def retrieve_all_payment_method(db : Session = Depends(get_db)):
    service = PaymentMethodService(db)
    payment_method = service.retrieve_all_payment_method()
    return payment_method

@payment_method.put("/payment_method/{payment_method_id}")
def update_payment_method(payment_method_id : int, request : PaymentMethodPatchRequest, db : Session = Depends(get_db)):
    is_active = request.is_active
    service = PaymentMethodService(db)
    payment_method = service.update_payment_method(payment_method_id, is_active)
    return payment_method

@payment_method.delete("/payment_method/{payment_method_id}")
def remove_payment_method(payment_method_id : int, db : Session = Depends(get_db)):
    service = PaymentMethodService(db)
    payment_method = service.remove_payment_method(payment_method_id)