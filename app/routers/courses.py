from fastapi import APIRouter, Depends, HTTPException
from ..core.supabase import supabase
from ..schemas.course import CourseCreate, CourseUpdate
from ..dependencies.roles import require_role
from ..dependencies.auth import get_current_user

router = APIRouter(prefix="/courses", tags=["Courses"])

@router.post("/")
def create_course(
    data: CourseCreate,
    user=Depends(require_role("instructor"))
):
    course = supabase.table("courses").insert({
        "title": data.title,
        "description": data.description,
        "provider_id": user.id,
        "status": "draft"
    }).execute()

    return course.data

@router.get("/my")
def get_my_courses(
    user=Depends(require_role("instructor"))
):
    courses = supabase.table("courses") \
        .select("*") \
        .eq("provider_id", user.id) \
        .execute()

    return courses.data

@router.patch("/{course_id}")
def update_course(
    course_id: str,
    data: CourseUpdate,
    user=Depends(require_role("instructor"))
):
    updated = supabase.table("courses") \
        .update(data.dict(exclude_unset=True)) \
        .eq("id", course_id) \
        .eq("provider_id", user.id) \
        .execute()

    if not updated.data:
        raise HTTPException(status_code=404, detail="Course not found")

    return updated.data

@router.patch("/{course_id}/publish")
def publish_course(
    course_id: str,
    user=Depends(require_role("instructor"))
):
    result = supabase.table("courses") \
        .update({"status": "published"}) \
        .eq("id", course_id) \
        .eq("provider_id", user.id) \
        .execute()

    if not result.data:
        raise HTTPException(status_code=404, detail="Course not found")

    return {"message": "Course published"}

@router.patch("/{course_id}/archive")
def archive_course(
    course_id: str,
    user=Depends(require_role("instructor"))
):
    supabase.table("courses") \
        .update({"status": "archived"}) \
        .eq("id", course_id) \
        .eq("provider_id", user.id) \
        .execute()

    return {"message": "Course archived"}

@router.get("/published")
def list_published_courses(user=Depends(get_current_user)):
    courses = supabase.table("courses") \
        .select("*") \
        .eq("status", "published") \
        .execute()

    return courses.data

@router.get("/{course_id}")
def get_course(course_id: str, user=Depends(get_current_user)):
    course = supabase.table("courses") \
        .select("*") \
        .eq("id", course_id) \
        .single() \
        .execute()

    if not course.data:
        raise HTTPException(status_code=404, detail="Course not found")

    return course.data

