from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import SessionLocal
from app.models.teacher_model import Teacher as TeacherModel
from app.schemas.teacher_schema import UpdateTeacher as TeacherSchema, UpdateTeacher

#from app import models, schemas 
from app.core.database import get_db

router = APIRouter(prefix="/teachers", tags=["Teachers"])


# GET /users
@router.get("/")
def get_teachers(db: Session = Depends(get_db)):
    return db.query(TeacherModel).all()

# GET /users/{id}
@router.get("/{teacher_id}")
def get_teacher(teacher_id: int, db: Session = Depends(get_db)):
    teacher = db.query(TeacherModel).filter(TeacherModel.teacher_id == teacher_id).first()
    if not teacher:
        raise HTTPException(status_code=404, detail="Teacher not found")
    return teacher

# POST /users
@router.post("/")
def create_teacher(teacher: TeacherSchema, db: Session = Depends(get_db)):
    new_teacher = TeacherModel(name=teacher.name, username=teacher.username, age=teacher.age, course=teacher.course)
    db.add(new_teacher)
    db.commit()
    db.refresh(new_teacher)
    return new_teacher

# PUT /users/{id}
@router.put("/{teacher_id}")
def update_teacher(teacher_id: int, teacher: UpdateTeacher, db: Session = Depends(get_db)):
    db_teacher = db.query(TeacherModel).filter(TeacherModel.teacher_id == teacher_id).first()
    if not db_teacher:
        raise HTTPException(status_code=404, detail="Teacher not found")

    if(teacher.name != None):
        db_teacher.name = teacher.name
    if(teacher.age != None):
        db_teacher.age = teacher.age
    if(teacher.username != None):
        db_teacher.username = teacher.username
    if(teacher.course != None):
        db_teacher.course = teacher.course
    
    db.commit()
    db.refresh(db_teacher)
    return db_teacher

# DELETE /users/{id}
@router.delete("/{teacher_id}")
def delete_teacher(teacher_id: int, db: Session = Depends(get_db)):
    db_teacher = db.query(TeacherModel).filter(TeacherModel.teacher_id == teacher_id).first()
    if not db_teacher:
        raise HTTPException(status_code=404, detail="Teacher not found")

    db.delete(db_teacher)
    db.commit()
    return {"detail": f"User {teacher_id} deleted successfully"}