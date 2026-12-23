from models.finance import LedgerAccountModel

class LedgerAccountRepository:
    def __init__(self, db):
        self.db = db

    def create_ledger_account(self, user_id, account_name, account_type, account_class, account_id, categories_id):
        ledger_account = LedgerAccountModel(user_id=user_id, account_name=account_name, account_type=account_type, account_class=account_class, account_id=account_id, categories_id=categories_id)
        self.db.add(ledger_account)
        #self.db.commit()
        #self.db.refresh(ledger_account)
        return ledger_account

    def retrieve_ledger_account(self):
        ledger_account = self.db.query(LedgerAccountModel).all()
        return ledger_account

    def update_ledger_account(self, ledger_account_id):
        ledger_account = self.db.query(LedgerAccountModel).filter(LedgerAccountModel.ledger_account_id == ledger_account_id).first()
        if ledger_account is None:
            return None
        self.db.commit()
        self.db.refresh(ledger_account)
    
    def remove_account(self, ledger_account_id):
        ledger_account = self.db.query(LedgerAccountModel).filter(LedgerAccountModel.ledger_account_id == ledger_account_id).first()
        if ledger_account is None:
            return None
        self.db.delete(ledger_account)
        self.commit()

    def search_by_account_id(self, account_id):
        ledger_account = self.db.query(LedgerAccountModel).filter(LedgerAccountModel.account_id == account_id).first()
        return ledger_account.ledger_account_id

    def search_by_categories_id(self, categories_id):
        ledger_account = self.db.query(LedgerAccountModel).filter(LedgerAccountModel.categories_id == categories_id).first()
        return ledger_account.ledger_account_id