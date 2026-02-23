from fastapi import APIRouter, Depends, HTTPException
from uuid import UUID
from typing import List

from ..schemas.module import ModuleCreate, ModuleUpdate, ModuleOut
from ..dependencies.auth import get_current_user
from ..dependencies.roles import require_instructor
from ..core.supabase import supabase

router = APIRouter(prefix="/modules", tags=["Modules"])

@router.post("/", response_model=ModuleOut)
def create_module(
    payload: ModuleCreate,
    user=Depends(get_current_user),
    _=Depends(require_instructor),
):
    try:
        response = supabase.table("course_modules").insert({
            "course_id": str(payload.course_id),
            "title": payload.title,
            "order_index": payload.order_index,
        }).execute()

        return response.data[0]

    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail="Module with this order already exists"
        )

@router.get("/course/{course_id}", response_model=List[ModuleOut])
def get_modules(course_id: UUID):
    response = (
        supabase
        .table("course_modules")
        .select("*")
        .eq("course_id", str(course_id))
        .order("order_index")
        .execute()
    )
    return response.data

@router.patch("/{module_id}", response_model=ModuleOut)
def update_module(
    module_id: UUID,
    payload: ModuleUpdate,
    user=Depends(get_current_user),
    _=Depends(require_instructor),
):
    data = payload.model_dump(exclude_unset=True)

    if not data:
        raise HTTPException(status_code=400, detail="No fields to update")

    response = (
        supabase
        .table("course_modules")
        .update(data)
        .eq("id", str(module_id))
        .execute()
    )

    if not response.data:
        raise HTTPException(status_code=404, detail="Module not found")

    return response.data[0]

@router.delete("/{module_id}")
def delete_module(
    module_id: UUID,
    user=Depends(get_current_user),
    _=Depends(require_instructor),
):
    supabase.table("course_modules").delete().eq("id", str(module_id)).execute()
    return {"message": "Module deleted"}
