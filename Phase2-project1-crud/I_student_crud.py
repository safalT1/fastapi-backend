"""
Project: Student Manager API (CRUD)
Run:
uvicorn I_student_crud:app --reload
"""

from fastapi import FastAPI,HTTPException
from pydantic import BaseModel


app=FastAPI(title="Student Manager API")


class Student(BaseModel):
    name: str
    age: int
    course: str

# Fake database 
STUDENT = []

@app.post("/students")
def add_student(student: Student):
    """
    Add a new student to the list
    """
    STUDENT.append(student)
    return {"message": "Student added successfully", 
            "student": student}

@app.get("/students")
def get_students():
    """
    Get all students
    """
    return STUDENT

# @app.put("/students/{student_name}")
# def update_student(student_name: str, updated_student: Student):
#     """
#     Update a student's information
#     """
#     for index, student in enumerate(STUDENT):
#         if student.name.casefold() == student_name.casefold():
#             STUDENT[index] = updated_student
#             return {"message": "Student updated successfully", 
#                     "student": updated_student}

#     return {"message": "Student not found"}




#pydentic model for update student
class StudentUpdate(BaseModel):
    age: int
    course: str

@app.put("/students/{student_name}")
def update_student(student_name: str , updated_data:StudentUpdate):
    for student in STUDENT:
        if student.name.lower() == student_name.lower():
            student.age = updated_data.age
            student.course = updated_data.course
            return {
                   "message": "Student update succssefully",
                   "student":student
            }
    return {"error": "Student not found "}    

#delete student by name
@app.delete("/students/{student_name}")
def delete_students(student_name: str):
    for index, student in enumerate(STUDENT):
         if student.name.lower() == student_name.lower():
             deleted_students = STUDENT.pop(index)

             return {
                 "message": "student delete  succssefully",
                 "student":deleted_students

             }




