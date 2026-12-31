from models.finance import AccountModel, TransactionModel, CategoriesModel
from sqlalchemy import func

class ReportRepository:
    def __init__(self, db):
        self.db = db
        self.income_categories_id = self.db.query(TransactionModel).filter(CategoriesModel.category_type == "Income").first().categories_id
        self.expense_categories_id = self.db.query(TransactionModel).filter(CategoriesModel.category_type == "Expense").first().categories_id

    def get_report_summary(self):
        total_income = self.db.query(func.sum(TransactionModel.amount_paise)).filter(TransactionModel.categories_id == self.income_categories_id).scalar()
        total_expense = self.db.query(func.sum(TransactionModel.amount_paise)).filter(TransactionModel.categories_id == self.expense_categories_id).scalar()
        response = {"total_income":total_income, "total_expense":total_expense}
        return response

    def get_report_account(self):
        accounts = self.db.query(AccountModel).all()
        response = []
        for account in accounts:
            total_income = self.db.query(func.sum(TransactionModel.amount_paise)).filter(TransactionModel.categories_id == self.income_categories_id, TransactionModel.account_id == account.account_id).scalar()
            total_expense = self.db.query(func.sum(TransactionModel.amount_paise)).filter(TransactionModel.categories_id == self.expense_categories_id, TransactionModel.account_id == account.account_id).scalar()
            data = {"account_type":account.account_type, "total_income":total_income, "total_expense":total_expense}
            response.append(data)
        return response 

    def get_report_category(self):
        return report

    def get_report_month(self):
        return report

    def get_report_transactions(self):
        return report