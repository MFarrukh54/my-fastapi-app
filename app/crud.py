from sqlalchemy.orm import Session
from app.models.user import User
from app.auth import hash_password
from typing import Optional

def get_user_by_email(db: Session, email: str) -> Optional[User]:
    return db.query(User).filter(User.email == email).first()

def get_user(db: Session, user_id: int) -> Optional[User]:
    return db.get(User, user_id)

def create_user(db: Session, email: str, full_name: str, password: str, role: str = "user") -> User:
    hashed = hash_password(password)
    user = User(email=email, full_name=full_name, hashed_password=hashed, role=role)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def update_user(db: Session, user: User, full_name: Optional[str] = None, password: Optional[str] = None) -> User:
    if full_name:
        user.full_name = full_name
    if password:
        user.hashed_password = hash_password(password)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def delete_user(db: Session, user: User):
    db.delete(user)
    db.commit()
