from repos.finance.categories_repo import CategoriesRepository
from services.finance.ledger_account_service import LedgerAccountService

class CategoryService:
    def __init__(self, db):
        self.db = db
        self.categories_repository = CategoriesRepository(self.db)
        

    def create_categories(self, user_id, category_name, category_type, parent_category_id):
        categories = self.categories_repository.create_categories(user_id, category_name, category_type, parent_category_id)
        print(categories.categories_id)
        service = LedgerAccountService(self.db)
        account_class = "Expense"
        ledger_account = service.create_ledger_account(user_id, category_name, category_type, account_class, categories_id=categories.categories_id)
        self.db.commit()
        self.db.refresh(categories)
        return categories

    def retrieve_all_categories(self):
        return self.categories_repository.retrieve_all_categories()
    
    def update_categories(self, categories_id):
        return self.categories_repository.update_categories(categories_id, is_active)
    
    def remove_categories(self, categories_id):
        return self.categories_repository.remove_categories(categories_id)