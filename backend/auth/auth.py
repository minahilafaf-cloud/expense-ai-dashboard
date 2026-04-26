# from fastapi import APIRouter, HTTPException
# from auth.schemas import UserCreate, UserLogin
# from auth.utils import hash_password, verify_password

# router = APIRouter()

# # temporary (later DB use karenge)
# fake_users = {}

# @router.post("/signup")
# def signup(user: UserCreate):
#     if user.email in fake_users:
#         raise HTTPException(status_code=400, detail="User already exists")

#     fake_users[user.email] = hash_password(user.password)
#     return {"message": "User created successfully"}

# @router.post("/login")
# def login(user: UserLogin):
#     if user.email not in fake_users:
#         raise HTTPException(status_code=400, detail="User not found")

#     if not verify_password(user.password, fake_users[user.email]):
#         raise HTTPException(status_code=400, detail="Wrong password")

#     return {"message": "Login successful"}








# from fastapi import APIRouter, HTTPException
# from auth.schemas import UserCreate, UserLogin
# from auth.utils import hash_password, verify_password
# from auth.jwt_handler import create_access_token
# import sqlite3

# router = APIRouter()

# DB_PATH = "database/expenses.db"

# @router.post("/signup")
# def signup(user: UserCreate):
#     conn = sqlite3.connect(DB_PATH)
#     cursor = conn.cursor()

#     cursor.execute("SELECT * FROM users WHERE email=?", (user.email,))
#     if cursor.fetchone():
#         raise HTTPException(status_code=400, detail="User already exists")

#     hashed_pw = hash_password(user.password)

#     cursor.execute("INSERT INTO users (email, password) VALUES (?, ?)",
#                    (user.email, hashed_pw))
#     conn.commit()
#     conn.close()

#     return {"message": "User created successfully"}

# @router.post("/login")
# def login(user: UserLogin):
#     conn = sqlite3.connect(DB_PATH)
#     cursor = conn.cursor()

#     cursor.execute("SELECT * FROM users WHERE email=?", (user.email,))
#     db_user = cursor.fetchone()
#     conn.close()

#     if not db_user:
#         raise HTTPException(status_code=400, detail="User not found")

#     if not verify_password(user.password, db_user[2]):
#         raise HTTPException(status_code=400, detail="Wrong password")

#     token = create_access_token({"sub": user.email})

#     return {
#         "message": "Login successful",
#         "access_token": token
#     }








from fastapi import APIRouter, HTTPException
from auth.schemas import UserCreate, UserLogin
from auth.utils import hash_password, verify_password
from .jwt_handler import create_access_token   # ✅ FIXED LINE
import sqlite3

router = APIRouter()

DB_PATH = "database/expenses.db"

@router.post("/signup")
def signup(user: UserCreate):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users WHERE email=?", (user.email,))
    if cursor.fetchone():
        raise HTTPException(status_code=400, detail="User already exists")

    hashed_pw = hash_password(user.password)

    cursor.execute("INSERT INTO users (email, password) VALUES (?, ?)",
                   (user.email, hashed_pw))
    conn.commit()
    conn.close()

    return {"message": "User created successfully"}

@router.post("/login")
def login(user: UserLogin):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users WHERE email=?", (user.email,))
    db_user = cursor.fetchone()
    conn.close()

    if not db_user:
        raise HTTPException(status_code=400, detail="User not found")

    if not verify_password(user.password, db_user[2]):
        raise HTTPException(status_code=400, detail="Wrong password")

    token = create_access_token({"sub": user.email})

    return {
        "message": "Login successful",
        "access_token": token
    }