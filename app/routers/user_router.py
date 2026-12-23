from fastapi import FastAPI, APIRouter, Depends, HTTPException, status
from services.user_service import UserService
from schemas.user import UserPostRequest, UserPatchRequest, UserLoginPostRequest
from database.database import get_db
from sqlalchemy.orm import Session

user = APIRouter()

@user.post("/user")
def create_user(request : UserPostRequest, db : Session = Depends(get_db)):
    username = request.username
    email = request.email
    password = request.password
    service = UserService(db)
    user = service.create_user(username, email, password)
    # please add error http scenario
    return user

@user.get("/user")
def retrieve_all_user(db : Session = Depends(get_db)):
    service = UserService(db)
    user = service.retrieve_all_user()
    # please add error http scenario
    return user

@user.get("/user/{user_id}")
def retrieve_user(user_id : int, db : Session = Depends(get_db)):
    service = UserService(db)
    user = service.retrieve_user(user_id)
        # please add error http scenario
    return user


@user.put("/user/{user_id}")
def update_user(request : UserPatchRequest, db : Session = Depends(get_db)):
    username = request.username
    email = request.email
    password = request.password
    is_active = request.is_active
    service = UserService(db)
    user = service.update_user(user_id, username, email, password, is_active)
    # please add error http scenario
    return user


@user.delete("/user/{user_id}", status_code = status.HTTP_204_NO_CONTENT)
def delete_user(user_id : int, db : Session = Depends(get_db)):
    service = UserService(db)
    # please add error http scenario
    user = service.remove_user(user_id)

@user.post("/user/login")
def login(request : UserLoginPostRequest, db : Session = Depends(get_db)):
    service = UserService(db)
    user_id = request.user_id
    username = request.username
    password = request.password
    access_token = service.login(user_id, username, password)
    return access_token