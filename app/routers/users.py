from fastapi import APIRouter, HTTPException, Depends
from app.db import db
from app.utils.auth import hash_password, verify_password, create_access_token, decode_access_token

from app.config import settings

router = APIRouter(prefix="/users", tags=["Users"])


@router.post("/register")
def register_user(email: str, password: str):
    existing_user = db.users.find_one({"email": email})
    if existing_user:
        raise HTTPException(status_code=400, detail="User already exists")

    hashed_pw = hash_password(password)
    user = {"email": email, "password": hashed_pw}
    db.users.insert_one(user)

    return {"message": "User registered successfully"}


@router.post("/login")
def login_user(email: str, password: str):
    user = db.users.find_one({"email": email})
    if not user or not verify_password(password, user["password"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token({"sub": email})
    return {"access_token": token, "token_type": "bearer"}


@router.get("/me")
def get_me(payload: dict = Depends(decode_access_token)):
    return {"user": payload.get("sub")}
