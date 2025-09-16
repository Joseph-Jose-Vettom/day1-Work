"""
Database configuration module.
This module sets up the database connection, session management, and defines constants
used throughout the application for authentication.
"""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Database connection string - using SQLite for simplicity
DATABASE_URL = "sqlite:///./test.db"
# Secret key used for JWT token encryption - should be more secure in production
SECRET_KEY = "lol10020"  
# Algorithm used for JWT token generation
ALGORITHM = "HS256"

# Create SQLAlchemy engine with SQLite-specific parameters
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
# Create session factory bound to our engine
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
# Base class for all models
Base = declarative_base()

def get_db():
    """
    Database session dependency.
    Creates a new database session for each request and closes it when the request is done.
    
    Yields:
        Session: SQLAlchemy database session
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()