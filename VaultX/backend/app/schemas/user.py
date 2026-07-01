"""
VaultX User Schemas
"""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, EmailStr, Field


# -----------------------------------------------------------------------------
# Base Schema
# -----------------------------------------------------------------------------

class UserBase(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    email: EmailStr
    first_name: Optional[str] = Field(default=None, max_length=100)
    last_name: Optional[str] = Field(default=None, max_length=100)


# -----------------------------------------------------------------------------
# Register
# -----------------------------------------------------------------------------

class UserCreate(UserBase):
    password: str = Field(..., min_length=8, max_length=128)


# -----------------------------------------------------------------------------
# Login
# -----------------------------------------------------------------------------

class UserLogin(BaseModel):
    email: EmailStr
    password: str


# -----------------------------------------------------------------------------
# Update
# -----------------------------------------------------------------------------

class UserUpdate(BaseModel):
    username: Optional[str] = Field(default=None, min_length=3, max_length=50)
    first_name: Optional[str] = Field(default=None, max_length=100)
    last_name: Optional[str] = Field(default=None, max_length=100)
    profile_image: Optional[str] = None


# -----------------------------------------------------------------------------
# Response
# -----------------------------------------------------------------------------

class UserResponse(UserBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    profile_image: Optional[str]
    is_active: bool
    is_verified: bool
    is_superuser: bool
    created_at: datetime
    updated_at: datetime


# -----------------------------------------------------------------------------
# JWT Token
# -----------------------------------------------------------------------------

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class TokenPayload(BaseModel):
    sub: str