# controllers/student_controller.py

from fastapi import UploadFile, File, Form, HTTPException
from sqlalchemy.orm import Session

from services.student_service import (
    create_student,
    get_students,
    get_student,
    update_student,
    delete_student,
)


def add_student_controller(
    db: Session,
    name: str = Form(...),
    phone: str = Form(...),
    place: str = Form(...),
    picture: UploadFile = File(...)
):
    return create_student(
        db=db,
        name=name,
        phone=phone,
        place=place,
        picture=picture
    )


def list_students_controller(db: Session):
    return get_students(db)


def get_student_controller(student_id: int, db: Session):

    student = get_student(db, student_id)

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student


def update_student_controller(
    student_id: int,
    db: Session,
    name: str = Form(...),
    phone: str = Form(...),
    place: str = Form(...),
    picture: UploadFile = File(None)
):

    student = update_student(
        db=db,
        student_id=student_id,
        name=name,
        phone=phone,
        place=place,
        picture=picture
    )

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student


def delete_student_controller(student_id: int, db: Session):

    student = delete_student(db, student_id)

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return {
        "message": "Student deleted successfully"
    }