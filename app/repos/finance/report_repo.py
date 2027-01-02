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
            data = {"account_id": account.account_id, "account_name": account.account_name, "account_type":account.account_type, "total_income":total_income, "total_expense":total_expense, "balance_paise": account.balance_paise}
            response.append(data)
        return response 

    def get_report_category(self):
        category = self.db.query(CategoriesModel).all()
        return category

    def get_report_month(self):
        transactions = self.db.query(TransactionModel, AccountModel, CategoriesModel).
        join(TransactionModel.accounts).
        join(TransactionModel.categories).
        filter(TransactionModel.transaction_date <= datetime.now())
        return transactions

    def get_report_transactions(self):
        transactions = self.db.query(TransactionModel, AccountModel, CategoriesModel).
        join(TransactionModel.accounts).
        join(TransactionModel.categories).
        all()
        transaction = []
        for transaction in transactions:
            data = {"transaction_id": transaction.transaction_id, "transaction_date": transaction.transaction_date, "description": transaction.description,
            "account_name": transaction.account_name, "category_name": transaction.category_name, "transaction_type": transaction.transaction_type, "amount_paise": transaction.amount_paise}
            transaction.append(data)
        return transaction