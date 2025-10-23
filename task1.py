'''
1️⃣ Create a Pydantic model:
class Student(BaseModel):
    name: str
    age: int
    department: str

2️⃣ Use a dictionary as a fake database:
students_db: Dict[int, Student] = {}
student_id_counter = 0

3️⃣ Implement the following endpoints:
HTTP Method	Endpoint	Description
POST	/students/	Create a new student (auto-generate ID)
GET	/students/	Get a list of all students
GET	/students/{student_id}	Get details of one student by ID
PUT	/students/{student_id}	Update a student’s info
DELETE	/students/{student_id}	Delete a student by ID
'''



from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from typing import Dict


app = FastAPI()
class Student(BaseModel):
    name: str
    age: int
    department: str
student_db:Dict[int, Student]= {}
student_id_counter = 0


@app.post("/students")
def create(student:Student):
    global student_id_counter
    student_id_counter +=1
    student_db[student_id_counter] = student
    return {
        "status": True,
        "id": student_id_counter,
        "data": student
    }

@app.get("/")
def get_all():
    return student_db

@app.get("student/{student_id}")
def get_part(student_id:int):
    if student_id not in student_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="no such database"
        )
    return student_db[student_id]

@app.put("/student{student_id}")
def updater(student_id: int,updated:Student):
    student_db[student_id] = updated
    return {
        "status": True,
        "id": student_id,
        "stat": updated
    }

