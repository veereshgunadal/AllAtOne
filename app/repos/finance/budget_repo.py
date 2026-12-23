from models.finance import BudgetModel

class BudgetRepository:
    def __init__(self, db):
        self.db = db

    def create_budget(self, user_id, categories_id, budget_amount_paise, period_type, start_date, end_date):
        budget = BudgetModel(user_id = user_id, categories_id=categories_id, budget_amount_paise=budget_amount_paise, period_type=period_type, start_date=start_date, end_date=end_date)
        self.db.add(budget)
        self.db.commit()
        self.db.refresh(budget)
        return budget

    def retrieve_all_budget(self):
        budget = self.db.query(BudgetModel).all()
        return budget

    def update_budget(self, budget_id):
        budget = self.db.query(BudgetModel).filter(BudgetModel.budget_id == budget_id).first()
        if budget is None:
            return None
        budget.is_active = is_active
        self.db.commit()
        self.db.refresh(budget)
    
    def remove_account(self, budget_id):
        budget = self.db.query(BudgetModel).filter(BudgetModel.budget_id == budget_id).first()
        if budget is None:
            return None
        self.db.delete(budget)
        self.commit()