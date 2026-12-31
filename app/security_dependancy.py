from fastapi import Depends
from security import verify_access_token
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

bearer_schema = HTTPBearer()

def get_authenticated_user(credentials : HTTPAuthorizationCredentials = Depends(bearer_schema)):
    token = credentials.credentials
    user_id = verify_access_token(token)
    return user_id

