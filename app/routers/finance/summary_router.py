from fastapi import FastAPI, APIRouter, Depends, HTTPException, status
from services.finance.transaction_service import TransactionService
from services.user_service import UserService
from services.finance.summary_service import SummaryService
from database.database import get_db
from sqlalchemy.orm import Session
from datetime import datetime, date
from typing import Optional

from security_dependancy import get_authenticated_user

summary = APIRouter()

@summary.get("/allsummary")
def get_summary(db : Session = Depends(get_db), user_id : int = Depends(get_authenticated_user)):
    service = SummaryService(db)
    summary = service.get_summary()
    return summary
