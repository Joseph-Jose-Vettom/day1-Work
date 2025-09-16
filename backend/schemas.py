from pydantic import BaseModel
from pydantic.networks import EmailStr

"""
Pydantic schemas for request and response validation.
These schemas define the structure of data sent to and from the API.
"""

class RegisterIn(BaseModel):
    """User registration input schema"""
    email: EmailStr     # Email validation
    password: str       # Password field

class LoginIn(BaseModel):
    """User login input schema"""
    email: EmailStr     # Email for login
    password: str       # Password for authentication

class TokenOut(BaseModel):
    """Token response schema"""
    access_token: str   # JWT token
    token_type: str = "bearer"  # OAuth2 token type