from models.user import UserModel

class UserRepository:
    def __init__(self, db):
        self.db = db

    def create_user(self, username, email, password):
        user = UserModel(username = username, email = email, password_hash = password)
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user

    def retrieve_all_user(self):
        user = self.db.query(UserModel).all()
        return user

    def retrieve_user(self, user_id):
        user = self.db.query(UserModel).filter(UserModel.user_id == user_id).first()
        return user
    
    def update_user(self, user_id, username, email, password, is_active):
        user = self.db.query(UserModel).filter(UserModel.user_id == user_id).first()
        if user is None:
            return None
        user.is_active = is_active
        self.db.commit()
        self.db.refresh(user)
        return user
    
    def remove_user(self, user_id):
        user = self.db.query(UserModel).filter(UserModel.user_id == user_id).first()
        if user is None:
            return None
        self.db.delete(user)
        self.db.commit()