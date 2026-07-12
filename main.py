from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Student(BaseModel):
    name: str
    age: int
    email: str

@app.get("/")
def home():
    return {"message": "FastAPI is working!"}

@app.post("/students")
def create_student(student: Student):
    return {
        "message": "Student created successfully",
        "data": student
    }