from typing import Optional
from pydantic import BaseModel

class LoginRequest(BaseModel):
    username: str
    password: str

class UserInfo(BaseModel):
    username: str
    displayName: str
    ou: str


class AuthResponse(BaseModel):
    authenticated: bool
    message: str
    user: Optional[UserInfo] = None
