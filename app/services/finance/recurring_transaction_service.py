from repos.finance.recurring_transaction_repo import RecurringTransactionRepository

class RecurringTransactionService:
    def __init__(self, db):
        self.db = db
        self.recurring_transaction_repository = RecurringTransactionRepository(self.db)

    def create_recurring_transaction(self, user_id, account_id, categories_id, transaction_type, amount_paise, frequency, description, start_date, next_due_date, end_date):
        return self.recurring_transaction_repository.create_recurring_transaction(user_id, account_id, categories_id, transaction_type, amount_paise, frequency, description, start_date, next_due_date, end_date)

    def retrieve_all_recurring_transaction(self):
        return self.recurring_transaction_repository.retrieve_all_recurring_transaction()
    
    def update_recurring_transaction(self, recurring_transaction_id, is_active):
        return self.recurring_transaction_repository.update_recurring_transaction(recurring_transaction_id, is_active)
    
    def remove_recurring_transaction(self, recurring_transaction_id):
        return self.recurring_transaction_repository.remove_recurring_transaction(recurring_transaction_id)