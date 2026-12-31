from repos.finance.report_repo import ReportRepository

class ReportService:
    def __init__(self, db):
        self.db = db
        self.report_repository = ReportRepository(self.db)

    def get_report_summary(self):
        return self.report_repository.get_report_summary()

    def get_report_account(self):
        return self.report_repository.get_report_account()

    def get_report_category(self):
        return self.report_repository.get_report_category()

    def get_report_month(self):
        return self.report_repository.get_report_month()

    def get_report_transactions(self):
        return self.report_repository.get_report_transactions()