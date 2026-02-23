from fastapi import Header, HTTPException, status
from app.core.supabase import supabase


def get_current_user(access_token: str = Header(...)):
    """
    Extracts and validates Supabase JWT token from the `access_token` header
    """
    token = access_token
    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing access token header 'access_token'",
        )

    try:
        response = supabase.auth.get_user(token)
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired access token",
        )

    if not response or not response.user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Unauthorized"
        )

    return response.user
