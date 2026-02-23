from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from uuid import UUID
from typing import List

from ..schemas.lesson import LessonCreate, LessonOut
from ..dependencies.auth import get_current_user
from ..dependencies.roles import require_instructor
from ..services.storage import upload_lesson_video
from ..core.supabase import supabase

router = APIRouter(prefix="/lessons", tags=["Lessons"])

@router.post("/", response_model=LessonOut)
def create_lesson(
    payload: LessonCreate,
    user=Depends(get_current_user),
    _=Depends(require_instructor),
):
    response = supabase.table("lessons").insert({
        "module_id": str(payload.module_id),
        "title": payload.title,
        "order_index": payload.order_index,
        "is_free": payload.is_free
    }).execute()

    return response.data[0]

@router.post("/{lesson_id}/upload-video")
async def upload_video(
    lesson_id: UUID,
    file: UploadFile = File(...),
    user=Depends(get_current_user),
    _=Depends(require_instructor),
):
    path = await upload_lesson_video(file, str(lesson_id))

    supabase.table("lessons").update({
        "video_path": path
    }).eq("id", str(lesson_id)).execute()

    return {"video_path": path}

@router.get("/{lesson_id}/watch")
def watch_lesson(
    lesson_id: UUID,
    user=Depends(get_current_user),
):
    lesson = (
        supabase
        .table("lessons")
        .select("video_path, is_free, module_id")
        .eq("id", str(lesson_id))
        .single()
        .execute()
    )

    if not lesson.data["video_path"]:
        raise HTTPException(404, "No video")

    if not lesson.data["is_free"]:
        enrolled = supabase.table("enrollments") \
            .select("id") \
            .eq("user_id", user.id) \
            .execute()

        if not enrolled.data:
            raise HTTPException(403, "Enroll to watch")

    signed_url = supabase.storage.from_("lesson-videos") \
        .create_signed_url(lesson.data["video_path"], 3600)

    return {"url": signed_url["signedURL"]}

@router.post("/{lesson_id}/complete")
def mark_complete(
    lesson_id: UUID,
    user=Depends(get_current_user),
):
    enrollment = supabase.table("enrollments") \
        .select("id") \
        .eq("user_id", user.id) \
        .single() \
        .execute()

    supabase.table("progress").upsert({
        "enrollment_id": enrollment.data["id"],
        "lesson_id": str(lesson_id),
        "is_completed": True
    }).execute()

    return {"status": "completed"}
