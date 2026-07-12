import os
import shutil

from fastapi import UploadFile
from sqlalchemy.orm import Session

from models.student import Student
from database import student_collection


UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


# ==========================
# CREATE
# ==========================

def create_student(
    db: Session,
    name: str,
    phone: str,
    place: str,
    picture: UploadFile
):

    filename = picture.filename
    filepath = os.path.join(UPLOAD_DIR, filename)

    with open(filepath, "wb") as buffer:
        shutil.copyfileobj(picture.file, buffer)

    student = Student(
        name=name,
        phone=phone,
        place=place,
        picture=filepath
    )

    db.add(student)
    db.commit()
    db.refresh(student)

    student_collection.add(
        ids=[str(student.id)],
        documents=[
            f"""
            Name: {student.name}
            Phone: {student.phone}
            Place: {student.place}
            """
        ]
    )

    return student


# ==========================
# LIST
# ==========================

def get_students(db: Session):

    return db.query(Student).all()


# ==========================
# GET ONE
# ==========================

def get_student(db: Session, student_id: int):

    return db.query(Student).filter(
        Student.id == student_id
    ).first()


# ==========================
# UPDATE
# ==========================

def update_student(
    db: Session,
    student_id: int,
    name: str,
    phone: str,
    place: str,
    picture: UploadFile = None
):

    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if not student:
        return None

    student.name = name
    student.phone = phone
    student.place = place

    if picture:

        filename = picture.filename
        filepath = os.path.join(
            UPLOAD_DIR,
            filename
        )

        with open(filepath, "wb") as buffer:
            shutil.copyfileobj(
                picture.file,
                buffer
            )

        student.picture = filepath

    db.commit()
    db.refresh(student)

    student_collection.update(
        ids=[str(student.id)],
        documents=[
            f"""
            Name: {student.name}
            Phone: {student.phone}
            Place: {student.place}
            """
        ]
    )

    return student


# ==========================
# DELETE
# ==========================

def delete_student(
    db: Session,
    student_id: int
):

    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if not student:
        return None

    db.delete(student)
    db.commit()

    student_collection.delete(
        ids=[str(student_id)]
    )

    return student