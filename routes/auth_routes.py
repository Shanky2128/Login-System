from fastapi import APIRouter
from models.user_model import *
from services.auth_service import *

router = APIRouter()

@router.post("/signup")
def signup(user: UserSignup):
    return signup_user(user)

@router.post("/login")
def login(user: UserLogin):
    return login_user(user)

@router.post("/forgot-password")
def forgot(data: ForgotPassword):
    return forgot_password(data.email)

@router.post("/reset-password")
def reset(data: ResetPassword):
    return reset_password(data.token, data.new_password)