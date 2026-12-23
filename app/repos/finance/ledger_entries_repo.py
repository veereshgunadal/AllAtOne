from models.finance import LedgerEntriesModel

class LedgerEntriesRepository:
    def __init__(self, db):
        self.db = db

    def create_ledger_entries(self, transaction_id, ledger_account_id, debit_paise, credit_paise):
        ledger_entries = LedgerEntriesModel(transaction_id=transaction_id, ledger_account_id=ledger_account_id, debit_paise=debit_paise, credit_paise=credit_paise)
        self.db.add(ledger_entries)
        #self.db.commit()
        #self.db.refresh(ledger_entries)
        return ledger_entries

    def retrieve_ledger_entries(self):
        ledger_entries = self.db.query(LedgerEntriesModel).all()
        return ledger_entries

    def update_ledger_entries(self, ledger_entries_id):
        ledger_entries = self.db.query(LedgerEntriesModel).filter(LedgerEntriesModel.ledger_entries_id == ledger_entries_id).first()
        if ledger_entries is None:
            return None
        self.db.commit()
        self.db.refresh(ledger_entries)
    
    def remove_ledger_entries(self, ledger_entries_id):
        ledger_entries = self.db.query(LedgerEntriesModel).filter(LedgerEntriesModel.ledger_entries_id == ledger_entries_id).first()
        if ledger_entries is None:
            return None
        self.db.delete(ledger_entries)
        self.commit()