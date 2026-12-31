from repos.finance.summary_repo import SummaryRepository


class SummaryService:
    def __init__(self, db):
        self.db = db
        self.summary_repository = SummaryRepository(self.db)

    def get_summary(self):
        return self.summary_repository.get_summary()
