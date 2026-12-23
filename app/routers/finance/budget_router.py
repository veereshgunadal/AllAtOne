from fastapi import FastAPI, APIRouter, Depends, HTTPException, status
from schemas.finance import BudgetPostRequest, BudgetPatchRequest
from services.finance.budget_service import BudgetService

from database.database import get_db
from sqlalchemy.orm import Session

budget = APIRouter()


@budget.post("/budget")
def create_budget(request : BudgetPostRequest, db : Session = Depends(get_db)):
    user_id = request.user_id
    categories_id	= request.categories_id
    budget_amount_paise	= request.budget_amount_paise
    period_type	= request.period_type #	MONTHLY, YEARLY, CUSTOM
    start_date = request.start_date
    end_date = request.end_date
    service = BudgetService(db)
    budget = service.create_budget(user_id, categories_id, budget_amount_paise, period_type, start_date, end_date)
    # please add error http
    return budget

@budget.get("/budget")
def retrieve_all_budget(db : Session = Depends(get_db)):
    service = BudgetService(db)
    budget = service.retrieve_all_budget()
    return budget

@budget.put("/budget/{budget_id}")
def update_budget(request : BudgetPatchRequest, db : Session = Depends(get_db)):
    service = BudgetService(db)
    budget = service.update_budget()
    return budget

@budget.delete("/budget/{budget_id}")
def remove_budget(budget_id : int, db : Session = Depends(get_db)):
    service = BudgetService(db)
    budget = service.delete_budget()
    