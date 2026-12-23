from repos.finance.budget_repo import BudgetRepository

class BudgetService:
    def __init__(self, db):
        self.db = db
        self.budget_repository = BudgetRepository(self.db)

    def create_budget(self, user_id, categories_id, budget_amount_paise, period_type, start_date, end_date):
        return self.budget_repository.create_budget(user_id, categories_id, budget_amount_paise, period_type, start_date, end_date)

    def retrieve_all_budget(self):
        return self.budget_repository.retrieve_all_budget()
    
    def update_budget(self, budget_id):
        return self.budget_repository.update_budget(budget_id)
    
    def remove_budget(self, budget_id):
        return self.budget_repository.remove_budget(budget_id)