from fastapi import FastAPI, APIRouter, Depends, HTTPException, status
from services.finance.categories_service import CategoryService
from schemas.finance import CategoriesPostRequest, CategoriesPatchRequest
from database.database import get_db
from sqlalchemy.orm import Session

categories = APIRouter()

@categories.post("/categories")
def create_categories(request : CategoriesPostRequest, db : Session = Depends(get_db)):
    user_id	= request.user_id
    category_name = request.category_name
    category_type = request.category_type  #INCOME or EXPENSE
    parent_category_id = request.parent_category_id
    service = CategoryService(db)
    categories = service.create_categories(user_id, category_name, category_type, parent_category_id)
    # please add error http
    return categories

@categories.get("/categories")
def retrieve_all_categories(db : Session = Depends(get_db)):
    service = CategoryService(db)
    categories = service.retrieve_all_categories()
    # please add error http
    return categories

@categories.put("/categories/{categories_id}")
def update_categories(categories_id : int, request : CategoriesPatchRequest, db : Session = Depends(get_db)):
    service = CategoryService(db)
    categories = service.update_categories(categories_id, is_active)
    # please add error http
    return categories

@categories.delete("/categories/{categories_id}")
def remove_categories(categories_id : int, db : Session = Depends(get_db)):
    service = CategoryService(db)
    categories = service.remove_categories(categories_id)
    # please add error http
    