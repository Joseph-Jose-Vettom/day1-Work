"""User-related routes.

Contains example endpoint to fetch current user. In a real application this
would be protected by authentication and populated from the JWT subject.
"""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from models import User
from schemas import UserResponse

router = APIRouter(prefix="/users", tags=["users"])

@router.get("/me", response_model=UserResponse)
def get_me(db: Session = Depends(get_db)):
    """Return the first user record as a placeholder for an authenticated user."""
    user = db.query(User).first()
    return user
