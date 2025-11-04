from sqlalchemy import Column, Integer, String
from app.core.database import Base
class Teacher(Base):
    __tablename__ = "teachers"

    teacher_id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50))
    age = Column(Integer)
    username = Column(String(100))
    course = Column(String(50))