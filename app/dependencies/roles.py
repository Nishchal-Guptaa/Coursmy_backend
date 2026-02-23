from fastapi import Depends, HTTPException, status
from app.dependencies.auth import get_current_user
from app.core.supabase import supabase


def require_role(required_role: str):
    """
    Generic role checker
    """
    def role_dependency(user=Depends(get_current_user)):
        profile = (
            supabase
            .table("profiles")
            .select("role")
            .eq("id", user.id)
            .single()
            .execute()
        )

        if not profile.data:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Profile not found"
            )

        if profile.data["role"] != required_role:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Access denied"
            )

        return user

    return role_dependency


# 👇 Role shortcuts (THIS FIXES YOUR ISSUE)
require_student = require_role("student")
require_instructor = require_role("instructor")
require_admin = require_role("admin")
