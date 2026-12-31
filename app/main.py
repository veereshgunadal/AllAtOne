from fastapi import FastAPI
from models import *
from database.database import Base, engine

from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from fastapi import Request

#module 1
from routers.user_router import user
from routers.finance.account_router import account
from routers.finance.categories_router import categories
from routers.finance.payment_method_router import payment_method
from routers.finance.transaction_router import transaction
from routers.finance.budget_router import budget
from routers.finance.recurring_transaction_router import recurring_transaction
from routers.finance.summary_router import summary
from routers.finance.report_router import report

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(user)
app.include_router(account)
app.include_router(categories)
app.include_router(payment_method)
app.include_router(transaction)
app.include_router(budget)
app.include_router(recurring_transaction)
app.include_router(summary)
app.include_router(report)

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

@app.get("/register")
def register(request : Request):
    return templates.TemplateResponse("register.html", {"request":request})

@app.get("/login")
def login(request : Request):
    return templates.TemplateResponse("login.html", {"request":request})

@app.get("/dashboard")
def dashboard(request : Request):
    return templates.TemplateResponse("dashboard.html", {"request":request})

# whats the meaning of response_class = HTMLResponse

# router http method url should differen than ui url
# means if its same always call get call
# @user.get("/user") - get api call
# @app.get("/users") - get ui user call

@app.get("/accounts")
def account(request : Request):
    return templates.TemplateResponse("accounts.html", {"request": request})

@app.get("/category", response_class = HTMLResponse)
def account(request : Request):
    return templates.TemplateResponse("categories.html", {"request": request})

@app.get("/payment_methods", response_class = HTMLResponse)
def account(request : Request):
    return templates.TemplateResponse("payment_methods.html", {"request": request})

@app.get("/transactions", response_class = HTMLResponse)
def account(request : Request):
    return templates.TemplateResponse("transactions.html", {"request": request})

@app.get("/budgets", response_class = HTMLResponse)
def account(request : Request):
    return templates.TemplateResponse("budgets.html", {"request": request})

@app.get("/recurring_transactions", response_class = HTMLResponse)
def account(request : Request):
    return templates.TemplateResponse("recurring_transactions.html", {"request": request})

@app.get("/summary", response_class = HTMLResponse)
def summary(request : Request):
    return templates.TemplateResponse("dashboard.html", {"request": request})

@app.get("/reports", response_class = HTMLResponse)
def account(request : Request):
    return templates.TemplateResponse("reports.html", {"request": request})