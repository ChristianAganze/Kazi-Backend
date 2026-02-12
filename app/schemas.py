from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import List, Optional

# User Schemas
class UserBase(BaseModel):
    name: str
    email: EmailStr
    role: str
    phone: str
    city: str

class UserCreate(UserBase):
    password: str

class UserUpdate(BaseModel):
    name: Optional[str] = None
    phone: Optional[str] = None
    city: Optional[str] = None

class UserOut(UserBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

# Token Schemas
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None

# Service Schemas
class ServiceBase(BaseModel):
    title: str
    description: str
    category: str
    price: float

class ServiceCreate(ServiceBase):
    pass

class ServiceOut(ServiceBase):
    id: int
    worker_id: int
    created_at: datetime

    class Config:
        from_attributes = True

# Booking Schemas
class BookingBase(BaseModel):
    service_id: int
    date: datetime

class BookingCreate(BookingBase):
    pass

class BookingOut(BookingBase):
    id: int
    client_id: int
    worker_id: int
    status: str
    created_at: datetime

    class Config:
        from_attributes = True

# Review Schemas
class ReviewBase(BaseModel):
    booking_id: int
    rating: int
    comment: str

class ReviewCreate(ReviewBase):
    pass

class ReviewOut(ReviewBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True
