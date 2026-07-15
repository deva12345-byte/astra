from sqlalchemy import Column, Integer, String
from database import Base

class User(Base):
    __tablename__ = "user_login"

    id = Column(Integer, primary_key=True, index=True)
    phone = Column(String(15), unique=True)
    password = Column(String(255))