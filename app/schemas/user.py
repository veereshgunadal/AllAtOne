from pydantic import BaseModel, Field


class UserPostRequest(BaseModel):
    username : str
    email : str | None
    password : str

class UserPatchRequest(BaseModel):
    username : str | None = None
    email : str | None = None
    password : str | None = None
    is_active : bool = Field(default = True)

class UserProfilePostRequest(BaseModel):
    user_id : int
    full_name : str
    phone : str | None = None
    currency : str = Field(default = "INR")

class UserProfilePatchRequest(BaseModel):
    user_id : int | None = None
    full_name : str | None = None
    phone : str | None = None
    currency : str | None = None

class UserLoginPostRequest(BaseModel):
    user_id : int
    username : str
    password : str