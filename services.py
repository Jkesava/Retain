from sqlalchemy.orm import Session
from models import User
from schemas import UserCreate, UserUpdate, UserLogin
from fastapi import HTTPException

def create_user(db: Session, user: UserCreate):
    existing = db.query(User).filter((User.username == user.username) | (User.email == user.email)).first()
    if existing:
        raise HTTPException(status_code=400, detail="Username or email already exists")
    db_user = User(**user.dict())
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_user(db: Session, user_id: int):
    user = db.query(User).get(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

def update_user(db: Session, user_id: int, user_update: UserUpdate):
    user = get_user(db, user_id)
    for field, value in user_update.dict(exclude_unset=True).items():
        setattr(user, field, value)
    db.commit()
    db.refresh(user)
    return user

def delete_user(db: Session, user_id: int):
    user = get_user(db, user_id)
    db.delete(user)
    db.commit()
    return {"detail": "User deleted"}

def login_user(db: Session, credentials: UserLogin):
    user = db.query(User).filter(User.username == credentials.username).first()
    if not user or user.password != credentials.password:
        raise HTTPException(status_code=401, detail="Invalid username or password")
    return {"message": "Login successful", "user_id": user.id}

def search_users(db: Session, query: str):
    results = db.query(User).filter((User.username.contains(query)) | (User.email.contains(query))).all()
    return results

