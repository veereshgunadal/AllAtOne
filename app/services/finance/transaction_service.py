from repos.finance.transaction_repo import TransactionRepository
from repos.finance.ledger_account_repo import LedgerAccountRepository
from services.finance.ledger_entries_service import LedgerEntriesService

class TransactionService:
    def __init__(self, db):
        self.db = db
        self.transaction_repository = TransactionRepository(self.db)
        self.ledger_account_repository = LedgerAccountRepository(self.db)

    def create_transaction(self, user_id, account_id, categories_id, amount_paise, transaction_type, transaction_date, description, reference_number, payment_method_id, notes, status):
        transaction = self.transaction_repository.create_transaction(user_id, account_id, categories_id, amount_paise, transaction_type, transaction_date, description, reference_number, payment_method_id, notes, status)
        
        account_id_ledger_account = self.ledger_account_repository.search_by_account_id(account_id)
        category_id_ledger_account = self.ledger_account_repository.search_by_categories_id(categories_id)
        
        service = LedgerEntriesService(self.db)
        credit_paise = 0
        account_ledger_entries = service.create_ledger_entries(transaction.transaction_id, account_id_ledger_account, amount_paise, credit_paise)
        debit_paise = 0
        categories_ledger_entries = service.create_ledger_entries(transaction.transaction_id, category_id_ledger_account, debit_paise, amount_paise)
        self.db.commit()
        self.db.refresh(transaction)
        return transaction
    
    def retrieve_transaction_by_filter(self, from_date, to_date, types):
        return self.transaction_repository.retrieve_transaction_by_filter(from_date, to_date, types)

    def retrieve_all_transaction(self, start_date, end_date, types):
        return self.transaction_repository.retrieve_all_transaction(start_date, end_date, types)
    
    def update_transaction(self, transaction_id):
        return self.transaction_repository.update_transaction(transaction_id)
    
    def remove_transaction(self, transaction_id):
        return self.transaction_repository.remove_transaction(transaction_id)