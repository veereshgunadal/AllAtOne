from repos.finance.ledger_account_repo import LedgerAccountRepository

class LedgerAccountService:
    def __init__(self, db):
        self.db = db
        self.ledger_account_repository = LedgerAccountRepository(self.db)

    def create_ledger_account(self, user_id, account_name, account_type, account_class, account_id = None, categories_id = None):
        return self.ledger_account_repository.create_ledger_account(user_id, account_name, account_type, account_class, account_id, categories_id)

    def retrieve_all_ledger_account(self):
        return self.ledger_account_repository.retrieve_all_ledger_account()
    
    def update_ledger_account(self, ledger_account_id):
        return self.ledger_account_repository.update_ledger_account(ledger_account_id)
    
    def remove_ledger_account(self, ledger_account_id):
        return self.ledger_account_repository.remove_ledger_account(ledger_account_id)




