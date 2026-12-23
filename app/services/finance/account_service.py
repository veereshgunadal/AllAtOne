from repos.finance.account_repo import AccountRepository

from services.finance.ledger_account_service import LedgerAccountService

class AccountService:
    def __init__(self, db):
        self.db = db
        self.account_repository = AccountRepository(self.db)

    def create_account(self, user_id, account_name, account_type, opening_balance_paise, opening_date, credit_limit_paise):
        account = self.account_repository.create_account(user_id, account_name, account_type, opening_balance_paise, opening_date, credit_limit_paise)
        print(account.account_id)
        service = LedgerAccountService(self.db)
        account_class = "Income"
        ledger_account = service.create_ledger_account(user_id, account_name, account_type, account_class, account_id=account.account_id)
        self.db.commit()
        self.db.refresh(account)
        return account

    def retrieve_all_account(self):
        return self.account_repository.retrieve_all_account()

    def retrieve_account(self, account_id):
        return self.account_repository.retrieve_account(account_id)
    
    def update_account(self, account_id):
        return self.account_repository.update_account(account_id, is_active)
    
    def remove_account(self, account_id):
        return self.account_repository.remove_account(account_id)