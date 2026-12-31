from models.finance import RecurringTransactionModel

class RecurringTransactionRepository:
    def __init__(self, db):
        self.db = db

    def create_recurring_transaction(self, user_id, account_id, categories_id, transaction_type, amount_paise, frequency, description, start_date, next_due_date, end_date):
        recurring_transaction = RecurringTransactionModel(user_id=user_id, account_id=account_id, categories_id=categories_id, transaction_type=transaction_type, amount_paise=amount_paise, frequency=frequency, description=description, start_date=start_date, next_due_date=next_due_date, end_date=end_date)
        self.db.add(recurring_transaction)
        self.db.commit()
        self.db.refresh(recurring_transaction)
        return recurring_transaction

    def retrieve_all_recurring_transaction(self):
        recurring_transaction = self.db.query(RecurringTransactionModel).all()
        return recurring_transaction

    def update_recurring_transaction(self, recurring_transaction_id, is_active):
        recurring_transaction = self.db.query(RecurringTransactionModel).filter(RecurringTransactionModel.recurring_transaction_id == recurring_transaction_id).first()
        if recurring_transaction is None:
            return None
        recurring_transaction.is_active = is_active
        self.db.commit()
        self.db.refresh(recurring_transaction)
    
    def remove_recurring_transaction(self, recurring_transaction_id):
        recurring_transaction = self.db.query(RecurringTransactionModel).filter(RecurringTransactionModel.recurring_transaction_id == recurring_transaction_id).first()
        if recurring_transaction is None:
            return None
        self.db.delete(recurring_transaction)
        self.commit()