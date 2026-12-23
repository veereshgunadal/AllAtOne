from models.finance import AccountModel

class AccountRepository:
    def __init__(self, db):
        self.db = db

    def create_account(self, user_id, account_name, account_type, opening_balance_paise, opening_date, credit_limit_paise):
        account = AccountModel(user_id=user_id, account_name=account_name, account_type=account_type, opening_balance_paise=opening_balance_paise, opening_date=opening_date, credit_limit_paise=credit_limit_paise)
        self.db.add(account)
        self.db.flush()
        #self.db.commit()
        #self.db.refresh(account)
        return account

    def retrieve_all_account(self):
        account = self.db.query(AccountModel).all()
        return account

    def retrieve_account(self, account_id):
        account = self.db.query(AccountModel).filter(AccountModel.account_id == account_id).first()
        return account

    def update_account(self, account_id, is_active):
        account = self.db.query(AccountModel).filter(AccountModel.account_id == account_id).first()
        if account is None:
            return None
        account.is_active = is_active
        self.db.commit()
        self.db.refresh(account)
    
    def remove_account(self, account_id):
        account = self.db.query(AccountModel).filter(AccountModel.account_id == account_id).first()
        if account is None:
            return None
        self.db.delete(account)
        self.commit()