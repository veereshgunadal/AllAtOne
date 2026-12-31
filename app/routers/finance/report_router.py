from fastapi import FastAPI, APIRouter, Depends, HTTPException, status
from services.finance.report_service import ReportService
from services.user_service import UserService
from database.database import get_db
from sqlalchemy.orm import Session
from datetime import datetime, date
from typing import Optional
from security_dependancy import get_authenticated_user

report = APIRouter()

@report.get("/report/summary")
def get_report_summary(db : Session = Depends(get_db), user_id : int = Depends(get_authenticated_user)):
    service = ReportService(db)
    report = service.get_report_summary()
    return report

@report.get("/report/category")
def get_report_category(db : Session = Depends(get_db), user_id : int = Depends(get_authenticated_user)):
    service = ReportService(db)
    report = service.get_report_category()
    return report

@report.get("/report/account")
def get_report_account(db : Session = Depends(get_db), user_id : int = Depends(get_authenticated_user)):
    service = ReportService(db)
    report = service.get_report_account()
    return report

@report.get("/report/monthly")
def get_report_month(db : Session = Depends(get_db), user_id : int = Depends(get_authenticated_user)):
    service = ReportService(db)
    report = service.get_report_month()
    return report

@report.get("/report/transaction")
def get_report_transactions(db : Session = Depends(get_db), user_id : int = Depends(get_authenticated_user)):
    service = ReportService(db)
    report = service.get_report_transactions()
    return report