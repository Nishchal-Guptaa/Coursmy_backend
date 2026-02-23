from ..core.supabase import supabase
import uuid
from fastapi import UploadFile

BUCKET = "lesson-videos"

async def upload_lesson_video(file: UploadFile, lesson_id: str):
    file_bytes = await file.read()

    file_path = f"{lesson_id}/{file.filename}"

    supabase.storage.from_(BUCKET).upload(
        file_path,
        file_bytes,
        {"content-type": file.content_type}
    )

    return file_path

