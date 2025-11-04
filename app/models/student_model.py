from sqlalchemy import Column, Integer, String
from app.core.database import Base
class Student(Base):
    __tablename__ = "students"

    student_id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50))
    age = Column(Integer)
    username = Column(String(100))
    year = Column(String(50))