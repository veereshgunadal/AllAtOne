from models.finance import AccountModel, CategoriesModel, TransactionModel
from sqlalchemy import func

class SummaryRepository:
    def __init__(self, db):
        self.db = db
        
    def get_summary(self):
        total_balance = self.db.query(func.sum(AccountModel.opening_balance_paise)).filter(AccountModel.is_active == True).scalar()
        income_categories_id = self.db.query(CategoriesModel).filter(CategoriesModel.category_type == "Income").first().categories_id
        expense_categories_id = self.db.query(CategoriesModel).filter(CategoriesModel.category_type == "Expense").first().categories_id
        total_income = self.db.query(func.sum(TransactionModel.amount_paise)).filter(TransactionModel.categories_id == income_categories_id).scalar()
        total_expense = self.db.query(func.sum(TransactionModel.amount_paise)).filter(TransactionModel.categories_id == expense_categories_id).scalar()
        net_this_month = total_income - total_expense
        summary = {"total_balance" : total_balance, "total_income": total_income, "total_expense" : total_expense, "net_this_month" : net_this_month}
        return summary