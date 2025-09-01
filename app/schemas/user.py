from pydantic import BaseModel, EmailStr, constr
from typing import Optional
from datetime import datetime


class UserBase(BaseModel):
    email: EmailStr
    full_name: str
    role: Optional[str] = "user"

class UserCreate(UserBase):
    password: constr(min_length=8)

class UserUpdate(BaseModel):
    full_name: Optional[str] = None
    password: Optional[constr(min_length=8)] = None




class UserOut(BaseModel):
    id: int
    email: EmailStr
    name: str
    created_at: datetime   # <-- change from str to datetime

    class Config:
        orm_mode = True

# class UserOut(UserBase):
#     id: int
#     created_at: Optional[str] = None
#
#     class Config:
#         orm_mode = True

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
