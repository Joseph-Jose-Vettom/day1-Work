"""SQLAlchemy ORM models for users, tokens, and audit logs."""

from sqlalchemy import Column, Integer, String, Boolean, Enum, TIMESTAMP, ForeignKey
from sqlalchemy.orm import relationship
from database import Base
import enum

class UserRole(enum.Enum):
    """Enumerates supported user roles."""
    user = "user"
    admin = "admin"

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    role = Column(Enum(UserRole), default=UserRole.user)
    verified = Column(Boolean, default=False)
    created_at = Column(TIMESTAMP)
    updated_at = Column(TIMESTAMP)

    tokens = relationship("RefreshToken", back_populates="user")
    reset_tokens = relationship("ResetToken", back_populates="user")
    audit_logs = relationship("AuditLog", back_populates="user")


class RefreshToken(Base):
    __tablename__ = "refresh_tokens"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    token_hash = Column(String(255), nullable=False)
    issued_at = Column(TIMESTAMP)
    expires_at = Column(TIMESTAMP)
    revoked = Column(Boolean, default=False)

    user = relationship("User", back_populates="tokens")


class AuditLog(Base):
    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    event_type = Column(String(100), nullable=False)
    ip = Column(String(45))
    event_time = Column(TIMESTAMP)

    user = relationship("User", back_populates="audit_logs")


class ResetToken(Base):
    __tablename__ = "reset_tokens"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    token_hash = Column(String(255), nullable=False)
    expires_at = Column(TIMESTAMP)
    used = Column(Boolean, default=False)

    user = relationship("User", back_populates="reset_tokens")
