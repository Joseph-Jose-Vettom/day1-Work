"""
Authentication utility functions.
Provides JWT token creation and validation.
"""
from jose import jwt, JWTError
from database import SECRET_KEY, ALGORITHM

def create_token(data: dict):
    """
    Create a JWT token with the provided data.
    
    Args:
        data (dict): Payload to encode in the token
        
    Returns:
        str: Encoded JWT token
    """
    return jwt.encode(data, SECRET_KEY, algorithm=ALGORITHM)

def decode_token(token: str):
    """
    Decode and validate a JWT token.
    
    Args:
        token (str): JWT token to decode
        
    Returns:
        dict: Decoded token payload or None if invalid
    """
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except JWTError:
        return None