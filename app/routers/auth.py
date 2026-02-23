from fastapi import APIRouter, HTTPException, Header, Body, Cookie
from typing import Optional
from ..schemas.auth import SignUpRequest, SignInRequest, LogoutRequest
from ..core.supabase import supabase

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/signup")
def signup(data: SignUpRequest):
    if data.role not in ["student", "instructor"]:
        raise HTTPException(status_code=400, detail="Invalid role")

    # 1. Create auth user in Supabase
    auth_response = supabase.auth.sign_up(
        {"email": data.email, "password": data.password}
    )

    if auth_response.user is None:
        raise HTTPException(status_code=400, detail="User registration failed")

    user_id = auth_response.user.id

    # 2. Create profile entry
    profile_response = (
        supabase.table("profiles")
        .insert({"id": user_id, "full_name": data.full_name, "role": data.role})
        .execute()
    )

    return {
        "message": "User registered successfully",
        "user_id": user_id,
        "role": data.role,
    }


@router.post("/signin")
def signin(data: SignInRequest):
    auth_response = supabase.auth.sign_in_with_password(
        {"email": data.email, "password": data.password}
    )

    if auth_response.session is None:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    return {
        "access_token": auth_response.session.access_token,
        "refresh_token": auth_response.session.refresh_token,
        "user": auth_response.user,
    }


@router.post("/logout")
def logout(data: LogoutRequest):
    """Logout by revoking the session for the provided access token.

    Token can be provided in one of three ways:
    - Authorization header: "Bearer <token>"
    - JSON body: {"access_token": "<token>"}
    - Cookie: access_token
    """
    token = data.access_token

    if not token:
        raise HTTPException(
            status_code=401,
            detail=(
                "Missing access token. Provide it in Authorization header (Bearer <token>),"
                ' request body {"access_token": "..."}, or cookie \'access_token\'.'
            ),
        )

    try:
        supabase.auth.admin.sign_out(token)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=f"Logout failed: {str(exc)}")

    return {"message": "Logged out successfully"}
