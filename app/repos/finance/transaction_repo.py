from models.finance import TransactionModel, AccountModel, CategoriesModel
from datetime import datetime,time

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

    def retrieve_transaction_by_filter(self, from_date, to_date, types):
        transaction = self.db.query(TransactionModel).filter(from_date <= TransactionModel.transaction_date, to_date <= TransactionModel.transaction_date, types == TransactionModel.transaction_type).all()
        return transaction

    def retrieve_all_transaction(self, from_date, to_date, types):
        query = self.db.query(TransactionModel).join(AccountModel,TransactionModel.account_id == AccountModel.account_id).join(CategoriesModel,TransactionModel.categories_id == CategoriesModel.categories_id)
        #query = self.db.query(TransactionModel)
        if from_date:
            query = query.filter(TransactionModel.transaction_date >= from_date)
        if to_date:
            query = query.filter(TransactionModel.transaction_date <= to_date)
        if types:
            query = query.filter(TransactionModel.transaction_type == types)
        transaction = query.all()
        result = []
        for trans in transaction:
            # instead of below thing we can do one thing, for trans in transaction: {column_name: transactin_id}

            # for each column in transmodels, column_name : column_value
            data = {column.name: getattr(trans, column.name) 
                    for column in TransactionModel.__table__.columns
            }
            data["account_type"] = trans.account.account_type
            data["category_name"] = trans.categories.category_name
            result.append(data)
        return result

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