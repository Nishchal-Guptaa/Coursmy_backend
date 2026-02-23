from pydantic import BaseModel
from typing import Optional, Literal


CourseStatus = Literal["draft", "published", "archived"]

class CourseCreate(BaseModel):
    title: str
    description: Optional[str] = None


class CourseUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Literal[CourseStatus] = None


class CourseOut(BaseModel):
    id: str
    title: str
    description: Optional[str]
    status: str
    provider_id: Optional[str]
