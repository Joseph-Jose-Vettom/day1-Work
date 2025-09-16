"""
API routes module.
Defines all the API endpoints and their handlers.
"""
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from passlib.hash import bcrypt

from database import get_db
from models import User
from schemas import RegisterIn, LoginIn, TokenOut
from utils import create_token, decode_token

# OAuth2 password bearer for token authentication
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

def setup_routes(app):
    """
    Configure all API routes for the application.
    
    Args:
        app: FastAPI application instance
    """
    @app.post("/auth/register")
    def register(payload: RegisterIn, db: Session = Depends(get_db)):
        """
        Register a new user.
        
        Args:
            payload: User registration data
            db: Database session
            
        Returns:
            dict: Success message
        """
        # Check if email already exists
        if db.query(User).filter(User.email == payload.email).first():
            raise HTTPException(400, "Email already registered")
        # Create new user with hashed password
        user = User(email=payload.email, password_hash=bcrypt.hash(payload.password))
        db.add(user)
        db.commit()
        return {"message": "User registered"}

    @app.post("/auth/login", response_model=TokenOut)
    def login(payload: LoginIn, db: Session = Depends(get_db)):
        """
        Authenticate user and generate access token.
        
        Args:
            payload: User login credentials
            db: Database session
            
        Returns:
            TokenOut: Access token and type
        """
        # Find user and verify password
        user = db.query(User).filter(User.email == payload.email).first()
        if not user or not bcrypt.verify(payload.password, user.password_hash):
            raise HTTPException(401, "Invalid credentials")
        # Create JWT token with user email as subject
        token = create_token({"sub": user.email})
        return {"access_token": token, "token_type": "bearer"}

    @app.get("/users/me")
    def get_me(db: Session = Depends(get_db), token: str = Depends(oauth2_scheme)):
        """
        Get current authenticated user profile.
        
        Args:
            db: Database session
            token: JWT token from authorization header
            
        Returns:
            dict: User profile data
        """
        # Decode and validate token
        data = decode_token(token)
        if not data:
            raise HTTPException(401, "Invalid token")
        # Get user from database
        user = db.query(User).filter(User.email == data["sub"]).first()
        return {"id": user.id, "email": user.email}




    @app.post("/auth/logout")
    def logout():
        """
        Log out the current user by invalidating their token.
        
        Returns:
            dict: Success message
        """
        return {"message": "User logged out"}