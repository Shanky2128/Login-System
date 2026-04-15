from pydantic import BaseModel, EmailStr, Field

class UserSignup(BaseModel):
    username: str
    email: EmailStr
    password: str = Field(min_length=8)
    phone: str

class UserLogin(BaseModel):
    username_or_email: str
    password: str

class ForgotPassword(BaseModel):
    email: EmailStr

class ResetPassword(BaseModel):
    token: str
    new_password: str