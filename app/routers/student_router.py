from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import SessionLocal
from app.models.student_model import Student as StudentModel
from app.schemas.student_schema import Student as StudentSchema, UpdateStudent

#from app import models, schemas 
from app.core.database import get_db

router = APIRouter(prefix="/students", tags=["Students"])


# GET /users
@router.get("/")
def get_students(db: Session = Depends(get_db)):
    return db.query(StudentModel).all()

# GET /users/{id}
@router.get("/{student_id}")
def get_student(student_id: int, db: Session = Depends(get_db)):
    student = db.query(StudentModel).filter(StudentModel.student_id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student

# POST /users
@router.post("/")
def create_student(student: StudentSchema, db: Session = Depends(get_db)):
    new_student = StudentModel(name=student.name, username=student.username, age=student.age, year=student.year)
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student

# PUT /users/{id}
@router.put("/{student_id}")
def update_student(student_id: int, student: UpdateStudent, db: Session = Depends(get_db)):
    db_student = db.query(StudentModel).filter(StudentModel.student_id == student_id).first()
    if not db_student:
        raise HTTPException(status_code=404, detail="Student not found")

    if(student.name != None):
        db_student.name = student.name
    if(student.age != None):
        db_student.age = student.age
    if(student.username != None):
        db_student.username = student.username
    if(student.year != None):
        db_student.year = student.year
    
    db.commit()
    db.refresh(db_student)
    return db_student

# DELETE /users/{id}
@router.delete("/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    db_student = db.query(StudentModel).filter(StudentModel.student_id == student_id).first()
    if not db_student:
        raise HTTPException(status_code=404, detail="User not found")

    db.delete(db_student)
    db.commit()
    return {"detail": f"User {student_id} deleted successfully"}