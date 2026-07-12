# models.py

from sqlalchemy import Column, Integer, String
from database import Base


class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    phone = Column(String(20), nullable=False)
    place = Column(String(100), nullable=False)
    picture = Column(String(255), nullable=True)

    def __repr__(self):
        return f"<Student(id={self.id}, name='{self.name}')>"