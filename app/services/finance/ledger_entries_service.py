from repos.finance.ledger_entries_repo import LedgerEntriesRepository

class LedgerEntriesService:
    def __init__(self, db):
        self.db = db
        self.ledger_entries_repository = LedgerEntriesRepository(self.db)

    def create_ledger_entries(self, transaction_id, ledger_account_id, debit_paise=None, credit_paise=None):
        return self.ledger_entries_repository.create_ledger_entries(transaction_id, ledger_account_id, debit_paise, credit_paise)

    def retrieve_all_ledger_entries(self):
        return self.ledger_entries_repository.retrieve_all_ledger_account()
    
    def update_ledger_entries(self, ledger_entries_id):
        return self.ledger_entries_repository.update_ledger_account(ledger_entries_id)
    
    def remove_ledger_entries(self, ledger_entries_id):
        return self.ledger_entries_repository.remove_ledger_account(ledger_entries_id)

