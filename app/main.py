from fastapi import FastAPI
from models import *
from database.database import Base, engine

#module 1
from routers.user_router import user
from routers.finance.account_router import account
from routers.finance.categories_router import categories
from routers.finance.payment_method_router import payment_method
from routers.finance.transaction_router import transaction
from routers.finance.budget_router import budget
from routers.finance.recurring_transaction_router import recurring_transaction


app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(user)
app.include_router(account)
app.include_router(categories)
app.include_router(payment_method)
app.include_router(transaction)
app.include_router(budget)
app.include_router(recurring_transaction)