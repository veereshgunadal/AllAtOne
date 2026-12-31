from repos.user_repo import UserRepository
from security import create_access_token, verify_access_token, create_hashed_password, verify_hashed_password

class UserService:
    def __init__(self, db):
        self.db = db
        self.user_repository = UserRepository(self.db)

    def create_user(self, username, email, password):
        hashed_password = create_hashed_password(password)
        return self.user_repository.create_user(username, email, hashed_password)

    def retrieve_all_user(self):
        return self.user_repository.retrieve_all_user()

    def retrieve_user(self, user_id):
        return self.user_repository.retrieve_user(user_id)
    
    def update_user(self, user_id, username, email, password, is_active):
        return self.user_repository.update_user(user_id, username, email, password, is_active)
    
    def remove_user(self, user_id):
        return self.user_repository.remove_user(user_id)

    def login(self, user_id, username, password):
        user = self.user_repository.retrieve_user(user_id)
        if verify_hashed_password(password, user.password_hash):
            access_token = create_access_token(user_id, username)
            print(access_token)
            return access_token
        raise ValueError("Invalid Credentials")
        
        