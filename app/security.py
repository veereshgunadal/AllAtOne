from datetime import datetime,timedelta
from jose import jwt, JWTError
import hashlib
import os

ALGORITHM = "HS256"
EXPIRE_IN_MINUTES = 360000
SECRET_KEY = "ABC"

def create_access_token(username):
    jwt_payload = {"username":username, "exp": datetime.now() + timedelta(EXPIRE_IN_MINUTES)}
    token = jwt.encode(jwt_payload, SECRET_KEY, algorithm = ALGORITHM)
    return token

def verify_access_token(token):
    jwt_payload = jwt.decode(token, SECRET_KEY, algorithms = ALGORITHM)
    username = jwt_payload["username"]
    return username

def create_hashed_password(original_password : str):
    salt = os.urandom(16) # everytime salt is different value
    hashed = hashlib.pbkdf2_hmac("sha256", original_password.encode(), salt, 600000)
    hashed_password = salt.hex() + '$' + hashed.hex() # here salt mixing hashed value
    return hashed_password

def verify_hashed_password(original_password : str, hashed_password: str):
    salt, stored_hash = hashed_password.split('$') # here same stored salt value is taking to unmix
                                                                         # here unmix with same salt value
    temp_hash = hashlib.pbkdf2_hmac("sha256", original_password.encode(), bytes.fromhex(salt), 600000)
    if temp_hash.hex() == stored_hash:
        return True
    return False