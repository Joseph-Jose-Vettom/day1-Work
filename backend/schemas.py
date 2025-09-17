"""Pydantic request and response schemas."""

from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    """Payload for registering a new user."""
    email: EmailStr
    password: str

class UserLogin(BaseModel):
    """Payload for user login."""
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    """Serialized user model returned by API endpoints."""
    id: int
    email: EmailStr
    role: str
    verified: bool

    class Config:
        orm_mode = True
