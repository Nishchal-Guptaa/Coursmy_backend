from pydantic import BaseModel
from uuid import UUID

class LessonCreate(BaseModel):
    module_id: UUID
    title: str
    order_index: int
    is_free: bool = False

class LessonOut(BaseModel):
    id: UUID
    module_id: UUID
    title: str
    order_index: int
    video_path: str | None
    is_free: bool
