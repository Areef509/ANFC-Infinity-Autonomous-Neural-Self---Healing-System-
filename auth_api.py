from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from passlib.context import CryptContext
import jwt
import datetime

app = FastAPI()

SECRET = "anfc_secret_key"

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# TEMP DB (later replace with MongoDB/PostgreSQL)
users_db = {}

class User(BaseModel):
    username: str
    password: str

def hash_password(password):
    return pwd_context.hash(password)

def verify_password(password, hashed):
    return pwd_context.verify(password, hashed)

def create_token(username):
    payload = {
        "sub": username,
        "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=5)
    }
    return jwt.encode(payload, SECRET, algorithm="HS256")

# 🔐 Register
@app.post("/register")
def register(user: User):
    if user.username in users_db:
        raise HTTPException(status_code=400, detail="User exists")

    users_db[user.username] = hash_password(user.password)
    return {"msg": "User created"}

# 🔑 Login
@app.post("/login")
def login(user: User):
    if user.username not in users_db:
        raise HTTPException(status_code=400, detail="Invalid user")

    if not verify_password(user.password, users_db[user.username]):
        raise HTTPException(status_code=400, detail="Wrong password")

    token = create_token(user.username)
    return {"token": token}