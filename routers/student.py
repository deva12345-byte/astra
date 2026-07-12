# routers/student.py

from fastapi import APIRouter, Depends, UploadFile, File, Form
from sqlalchemy.orm import Session

from database import get_db

from controllers.student_controller import (
    add_student_controller,
    list_students_controller,
    get_student_controller,
    update_student_controller,
    delete_student_controller
)

router = APIRouter(
    prefix="/students",
    tags=["Students"]
)


# Add Student
@router.post("/")
def add_student(
    name: str = Form(...),
    phone: str = Form(...),
    place: str = Form(...),
    picture: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    return add_student_controller(
        db=db,
        name=name,
        phone=phone,
        place=place,
        picture=picture
    )


# List Students
@router.get("/")
def list_students(
    db: Session = Depends(get_db)
):
    return list_students_controller(db)


# Get Student By ID
@router.get("/{student_id}")
def get_student(
    student_id: int,
    db: Session = Depends(get_db)
):
    return get_student_controller(student_id, db)


# Update Student
@router.put("/{student_id}")
def update_student(
    student_id: int,
    name: str = Form(...),
    phone: str = Form(...),
    place: str = Form(...),
    picture: UploadFile = File(None),
    db: Session = Depends(get_db)
):
    return update_student_controller(
        student_id=student_id,
        db=db,
        name=name,
        phone=phone,
        place=place,
        picture=picture
    )


# Delete Student
@router.delete("/{student_id}")
def delete_student(
    student_id: int,
    db: Session = Depends(get_db)
):
    return delete_student_controller(student_id, db)