from models.finance import CategoriesModel

class CategoriesRepository:
    def __init__(self, db):
        self.db = db

    def create_categories(self, user_id, category_name, category_type, parent_category_id):
        categories = CategoriesModel(user_id=user_id, category_name=category_name, category_type=category_type, parent_category_id=parent_category_id)
        self.db.add(categories)
        self.db.flush()
        #self.db.commit()
        #self.db.refresh(categories)
        return categories

    def retrieve_all_categories(self):
        categories = self.db.query(CategoriesModel).all()
        return categories

    def update_categories(self, categories_id):
        categories = self.db.query(CategoriesModel).filter(CategoriesModel.categories_id == categories_id).first()
        if categories is None:
            return None
        categories.is_active = is_active
        self.db.commit()
        self.db.refresh(categories)
    
    def remove_account(self, categories_id):
        categories = self.db.query(CategoriesModel).filter(CategoriesModel.categories_id == categories_id).first()
        if categories is None:
            return None
        self.db.delete(categories)
        self.commit()