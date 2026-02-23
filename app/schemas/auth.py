from pydantic import BaseModel, EmailStr

class SignUpRequest(BaseModel):
    full_name: str
    email: EmailStr
    password: str
    role: str  # "student" or "instructor"


class SignInRequest(BaseModel):
    email: EmailStr
    password: str

class LogoutRequest(BaseModel):
    access_token: str