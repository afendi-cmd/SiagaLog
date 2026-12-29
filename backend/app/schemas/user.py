"""
User Pydantic schemas for request/response validation
"""
from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime

# Base user schema
class UserBase(BaseModel):
    """Base user fields"""
    name: str = Field(..., min_length=1, max_length=255)
    email: EmailStr
    phone: Optional[str] = Field(None, max_length=20)
    region: Optional[str] = Field(None, max_length=100)

# Schema for creating user
class UserCreate(UserBase):
    """Schema for user registration"""
    password: str = Field(..., min_length=8, max_length=100)
    role: Optional[str] = Field("reporter", pattern="^(super_admin|coordinator|driver|reporter)$")

# Schema for updating user
class UserUpdate(BaseModel):
    """Schema for updating user"""
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    phone: Optional[str] = Field(None, max_length=20)
    region: Optional[str] = Field(None, max_length=100)
    password: Optional[str] = Field(None, min_length=8, max_length=100)

# Schema for user response
class UserResponse(UserBase):
    """Schema for user response (without password)"""
    id: int
    role: str
    is_active: bool
    email_verified_at: Optional[datetime]
    created_at: datetime
    
    class Config:
        from_attributes = True  # For SQLAlchemy models

# Schema for user login
class UserLogin(BaseModel):
    """Schema for user login"""
    email: EmailStr
    password: str

# Schema for token response
class Token(BaseModel):
    """JWT token response"""
    access_token: str
    token_type: str = "bearer"

class TokenData(BaseModel):
    """Token payload data"""
    email: Optional[str] = None
