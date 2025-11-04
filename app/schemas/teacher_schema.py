from pydantic import BaseModel
from typing import Optional

class Teacher(BaseModel):
    name: str
    age: int
    username: str
    course: str

class UpdateTeacher(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None
    username: Optional[str] = None
    course: Optional[str] = None

