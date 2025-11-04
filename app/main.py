from fastapi import FastAPI
from app.routers import student_router
from app.routers import teacher_router
from app.core.database import engine
from app.models import student_model
from app.models import teacher_model


app = FastAPI(title="DEMO STRUCTURE OF FASTAPI")

# Create all database tables
student_model.Base.metadata.create_all(bind=engine)
teacher_model.Base.metadata.create_all(bind=engine)
#STUDENTS
app.include_router(student_router.router)
#TEACHERS
app.include_router(teacher_router.router)