
from fastapi import FastAPI,Depends
from database import engine
import database_models
from database import SessionLocal as session
from pydantic import BaseModel
from models import Student
from sqlalchemy.orm import Session

app = FastAPI()

database_models.Base.metadata.create_all(bind=engine)


@app.get("/")
def greet():
    return "welcome to fast api"


# students = [
#     Student(id=1, name="Alice Smith", age=20, course="Computer Science", email="alice@example.com"),
#     Student(id=2, name="Bob Jones", age=22, course="Mathematics", email="bob@example.com"),
#     Student(id=3, name="Charlie Day", age=19, course="Physics", email="charlie@example.com"),
# ]


def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()


# def init_db():
#     db = session()

#     count = db.query(database_models.Student).count()
#     if count == 0 :
#      for student in students:
#         db.add(database_models.Student(**student.model_dump()))

#     db.commit()

# init_db




app.get("/students/")
def get_all_students(db: Session = Depends(get_db)):
    db_students = db.query(database_models.Student).all()
    
    return db_students

@app.get("/students/{student_id}")
def get_student_by_id(student_id: int,db: Session = Depends(get_db)):
    db_student = db.query(database_models.Student).filter(database_models.Student.id == student_id).first()
    if db_student:
        return db_student
    return {"error": "Student not found"}


   

@app.post("/students/")
def create_student(student: Student,db: Session = Depends(get_db)):
    db.add(database_models.Student(**student.model_dump()))
    db.commit()
    return student


@app.put("/student/{student_id}")
def update_student(student_id : int,student: Student,db: Session = Depends(get_db)):
    db_student = db.query(database_models.Student).filter(database_models.Student.id == student.id).first()
    if db_student:
        db_student.age = student.age
        
        db.commit()
        return "Student Updated Successfully"
    else:
        return "No Student Found"
    


@app.delete("/student/{student_id}")
def delete_student(student_id: int,db: Session = Depends(get_db)):
    db_student = db.query(database_models.Student).filter(database_models.Student.id == student_id).first()
    if db_student:
        db.delete(db_student)
        db.commit()
        return "Student Deleted Successfully"
    else:
        return "No Student Found"