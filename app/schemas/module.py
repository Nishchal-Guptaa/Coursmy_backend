from pydantic import BaseModel
from uuid import UUID

class ModuleCreate(BaseModel):
    course_id: UUID
    title: str
    order_index: int

class ModuleUpdate(BaseModel):
    title: str | None = None
    order_index: int | None = None

class ModuleOut(BaseModel):
    id: UUID
    course_id: UUID
    title: str
    order_index: int
