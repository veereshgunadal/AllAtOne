from models.finance import TransactionModel

class TransactionRepository:
    def __init__(self, db):
        self.db = db

    def create_transaction(self,user_id, account_id, categories_id, amount_paise, transaction_type, transaction_date, description, reference_number, payment_method_id, notes, status):
        transaction = TransactionModel(user_id=user_id, account_id=account_id, categories_id=categories_id, amount_paise=amount_paise, transaction_type=transaction_type, transaction_date=transaction_date, description=description, reference_number=reference_number, payment_method_id=payment_method_id, notes=notes, status=status)
        self.db.add(transaction)
        self.db.flush()
        #self.db.commit()
        #self.db.refresh(transaction)
        return transaction

    def retrieve_all_transaction(self):
        transaction = self.db.query(TransactionModel).all()
        return transaction

    def update_transaction(self, transaction_id):
        transaction = self.db.query(TransactionModel).filter(TransactionModel.transaction_id == transaction_id).first()
        if transaction is None:
            return None
        transaction.is_active = is_active
        self.db.commit()
        self.db.refresh(transaction)
    
    def remove_transaction(self, categories_id):
        transaction = self.db.query(TransactionModel).filter(TransactionModel.transaction_id == transaction_id).first()
        if transaction is None:
            return None
        self.db.delete(transaction)
        self.commit()