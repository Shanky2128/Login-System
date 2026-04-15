from db.database import users_collection
from utils.hashing import hash_password, verify_password
from utils.token import create_access_token
from utils.validators import validate_password
from datetime import datetime
import uuid

def signup_user(user):
    # duplicate check
    if users_collection.find_one({"$or": [
        {"email": user.email},
        {"username": user.username}
    ]}):
        return {"error": "User already exists"}

    if not validate_password(user.password):
        return {"error": "Weak password"}

    hashed = hash_password(user.password)

    users_collection.insert_one({
        "username": user.username,
        "email": user.email,
        "password": hashed,
        "phone": user.phone,
        "created_at": datetime.utcnow()
    })

    return {"message": "User created successfully"}


def login_user(user):
    db_user = users_collection.find_one({
        "$or": [
            {"email": user.username_or_email},
            {"username": user.username_or_email}
        ]
    })

    if not db_user:
        return {"error": "User not found"}

    if not verify_password(user.password, db_user["password"]):
        return {"error": "Invalid credentials"}

    token = create_access_token({"sub": db_user["email"]})
    return {"access_token": token}


def forgot_password(email):
    user = users_collection.find_one({"email": email})
    if not user:
        return {"error": "Email not registered"}

    reset_token = str(uuid.uuid4())

    users_collection.update_one(
        {"email": email},
        {"$set": {"reset_token": reset_token}}
    )

    print(f"RESET TOKEN: {reset_token}")  # simulate email

    return {"message": "Reset token generated"}


def reset_password(token, new_password):
    user = users_collection.find_one({"reset_token": token})
    if not user:
        return {"error": "Invalid token"}

    hashed = hash_password(new_password)

    users_collection.update_one(
        {"reset_token": token},
        {
            "$set": {"password": hashed},
            "$unset": {"reset_token": ""}
        }
    )

    return {"message": "Password updated"}