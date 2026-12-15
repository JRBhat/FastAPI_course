'''
Dependency injection logic for the FastAPI application. This module defines functions that can be used as dependencies in FastAPI routes, 
allowing for the injection of common functionality such as authentication and authorization checks. For API key and JWT token verification, 
these dependencies can be used to enforce security measures and ensure that only authorized users can access certain endpoints. 
'''

from fastapi import Depends, HTTPException
from app.core.cconfig import settings
from app.core.security import verify_token

def get_api_key(api_key: str = Depends(settings.API_KEY_HEADER)):
    """
    Dependency function to verify the provided API key against the expected value.
    If the API key is invalid, raises an HTTPException with a 403 Forbidden status code.
    This function can be used as a dependency in FastAPI routes to enforce API key authentication.
    """
    if api_key != settings.API_KEY:
        raise HTTPException(
            status_code=403,
            detail="Invalid API Key",
        )
    return api_key

def get_current_user(token: str = Depends(settings.JWT_TOKEN_HEADER)):
    """
    Dependency function to verify the provided JWT token and retrieve the current user.
    If the token is invalid or expired, raises an HTTPException with a 401 Unauthorized status code.
    This function can be used as a dependency in FastAPI routes to enforce JWT token authentication.
    """
    payload = verify_token(token)
    if not payload:
        raise HTTPException(
            status_code=401,
            detail="Invalid JWT token"
        )
    return payload