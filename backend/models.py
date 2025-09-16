"""
Database models module.
Defines the ORM models that represent database tables.
"""
from database import Base, engine
from sqlalchemy import Column, Integer, String

class User(Base):
    """
    User model representing the 'users' table.
    Stores user authentication information.
    """
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)  # Primary key
    email = Column(String, unique=True, index=True)     # Unique email for login
    password_hash = Column(String)                      # Hashed password for security

# Create all tables in the database
Base.metadata.create_all(bind=engine)