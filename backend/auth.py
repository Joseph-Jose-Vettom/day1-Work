"""Authentication routes and password helpers.

Exposes FastAPI routes for user registration, login, token refresh, and logout.
Includes password hashing and verification utilities using passlib.
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from database import get_db
from datetime import datetime, timedelta
from models import User, RefreshToken
from schemas import UserCreate, UserLogin, UserResponse
from jwt_helper import create_access_token, create_refresh_token, decode_token

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
router = APIRouter(prefix="/auth", tags=["auth"])

def hash_password(password: str) -> str:
    """Return a secure hash for the given plaintext password."""
    return pwd_context.hash(password)

def verify_password(plain: str, hashed: str) -> bool:
    """Verify a plaintext password against its hash."""
    return pwd_context.verify(plain, hashed)

# REGISTER
@router.post("/register", response_model=UserResponse)
def register(user: UserCreate, db: Session = Depends(get_db)):
    """Create a new user account.

    Rejects if the email already exists. Stores a bcrypt hash of the password
    and returns the created user serialized by `UserResponse`.
    """
    existing = db.query(User).filter(User.email == user.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")

    new_user = User(email=user.email, password_hash=hash_password(user.password))
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

# LOGIN
@router.post("/login")
def login(user: UserLogin, db: Session = Depends(get_db)):
    """Authenticate a user and return access and refresh tokens."""
    db_user = db.query(User).filter(User.email == user.email).first()
    if not db_user or not verify_password(user.password, db_user.password_hash):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    access_token = create_access_token({"sub": db_user.id})
    refresh_token = create_refresh_token({"sub": db_user.id})

    # store hashed refresh token in DB
    token_entry = RefreshToken(
        user_id=db_user.id,
        token_hash=hash_password(refresh_token),
        issued_at=datetime.utcnow(),
        expires_at=datetime.utcnow() + timedelta(days=7),
        revoked=False
    )
    db.add(token_entry)
    db.commit()

    return {"access_token": access_token, "refresh_token": refresh_token, "token_type": "bearer"}

# REFRESH TOKEN
@router.post("/refresh")
def refresh(refresh_token: str, db: Session = Depends(get_db)):
    """Validate a refresh token and issue a new access token."""
    payload = decode_token(refresh_token)
    if not payload:
        raise HTTPException(status_code=401, detail="Invalid refresh token")

    user_id = payload.get("sub")
    tokens = db.query(RefreshToken).filter(
        RefreshToken.user_id == user_id,
        RefreshToken.revoked == False
    ).all()

    valid_token = next((t for t in tokens if verify_password(refresh_token, t.token_hash)), None)
    if not valid_token:
        raise HTTPException(status_code=401, detail="Invalid refresh token")

    access_token = create_access_token({"sub": user_id})
    return {"access_token": access_token, "token_type": "bearer"}

# LOGOUT
@router.post("/logout")
def logout(refresh_token: str, db: Session = Depends(get_db)):
    """Revoke the provided refresh token if it is found and valid."""
    tokens = db.query(RefreshToken).filter(RefreshToken.revoked == False).all()
    for t in tokens:
        if verify_password(refresh_token, t.token_hash):
            t.revoked = True
            db.commit()
            break
    return {"message": "Logged out"}
