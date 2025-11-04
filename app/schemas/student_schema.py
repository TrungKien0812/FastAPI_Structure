from pydantic import BaseModel
from typing import Optional

class Student(BaseModel):
    name: str
    age: int
    username: str
    year: str

class UpdateStudent(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None
    username: Optional[str] = None
    year: Optional[str] = None

