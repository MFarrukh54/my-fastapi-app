from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.schemas.user import UserCreate, UserOut, UserUpdate, Token
from app.db import get_db
from app import crud, auth
from app.models.user import User

router = APIRouter(prefix="/users", tags=["users"])

@router.post("/register", response_model=UserOut)
def register(user_in: UserCreate, db: Session = Depends(get_db)):
    existing = crud.get_user_by_email(db, user_in.email)
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    user = crud.create_user(db, email=user_in.email, full_name=user_in.full_name, password=user_in.password, role=user_in.role)
    return user

@router.post("/login", response_model=Token)
def login(form_data: Depends = Depends(auth.oauth2_scheme), db: Session = Depends(get_db)):
    # Note: using OAuth2PasswordBearer requires client to post form data (username/password)
    # For simpler testing we accept form-encoded data via OAuth2PasswordRequestForm if preferred.
    from fastapi.security import OAuth2PasswordRequestForm
    from fastapi import Depends as _Depends
    form = _Depends(OAuth2PasswordRequestForm)(None)
    # But we can't mix dependencies like this straightforwardly — use below standalone implementation for simplicity:
    raise HTTPException(status_code=501, detail="Use '/users/token' endpoint for login with form data")

from fastapi import Form

@router.post("/token", response_model=Token)
def token(username: str = Form(...), password: str = Form(...), db: Session = Depends(get_db)):
    user = crud.get_user_by_email(db, username)
    if not user or not auth.verify_password(password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Incorrect username or password")
    access_token = auth.create_access_token(subject=str(user.id))
    return {"access_token": access_token, "token_type": "bearer"}

@router.get("/me", response_model=UserOut)
def read_me(current_user: User = Depends(auth.get_current_user)):
    return current_user

@router.get("/{user_id}", response_model=UserOut)
def read_user(user_id: int, db: Session = Depends(get_db), current_user: User = Depends(auth.get_current_user)):
    # simple permission: allow only same user or extend later for admin
    if current_user.id != user_id:
        raise HTTPException(status_code=403, detail="Not allowed")
    user = crud.get_user(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.patch("/{user_id}", response_model=UserOut)
def patch_user(user_id: int, payload: UserUpdate, db: Session = Depends(get_db), current_user: User = Depends(auth.get_current_user)):
    if current_user.id != user_id:
        raise HTTPException(status_code=403, detail="Not allowed")
    user = crud.get_user(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    updated = crud.update_user(db, user, full_name=payload.full_name, password=payload.password)
    return updated

@router.delete("/{user_id}", status_code=204)
def remove_user(user_id: int, db: Session = Depends(get_db), current_user: User = Depends(auth.get_current_user)):
    if current_user.id != user_id:
        raise HTTPException(status_code=403, detail="Not allowed")
    user = crud.get_user(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    crud.delete_user(db, user)
    return {}
