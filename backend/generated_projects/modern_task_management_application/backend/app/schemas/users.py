import datetime
from typing import Optional, List
from pydantic import BaseModel, EmailStr, Field

class UserBase(BaseModel):
    email: EmailStr
    name: Optional[str] = None

class UserCreate(UserBase):
    hashed_password: str

class UserUpdate(UserBase):
    email: Optional[EmailStr] = None
    name: Optional[str] = None
    # Hashed password changes should ideally be a separate, secured endpoint

class UserResponse(UserBase):
    id: int
    created_at: datetime.datetime
    updated_at: datetime.datetime

    class Config:
        from_attributes = True
