from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
import uvicorn

# Create FastAPI App
app = FastAPI(
    title="Student Management API",
    description="A simple FastAPI project for managing students",
    version="1.0.0"
)

# Fake Database
students = []

# Student Model
class Student(BaseModel):
    id: int
    name: str
    course: str
    age: int


# Home Route
@app.get("/")
def home():
    return {
        "message": "Welcome to Student Management API 🚀"
    }


# Get All Students
@app.get("/students", response_model=List[Student])
def get_students():
    return students


# Add Student
@app.post("/students")
def add_student(student: Student):
    students.append(student)

    return {
        "message": "Student added successfully ✅",
        "student": student
    }


# Get Student By ID
@app.get("/students/{student_id}")
def get_student(student_id: int):

    for student in students:
        if student.id == student_id:
            return student

    return {
        "error": "Student not found ❌"
    }


# Delete Student
@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    for student in students:
        if student.id == student_id:
            students.remove(student)

            return {
                "message": "Student deleted successfully 🗑️"
            }

    return {
        "error": "Student not found ❌"
    }


# Run Server
if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )