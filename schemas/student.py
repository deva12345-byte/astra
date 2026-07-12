from pydantic import BaseModel


class StudentBase(BaseModel):
    name: str
    phone: str
    place: str


class StudentCreate(StudentBase):
    pass


class StudentUpdate(StudentBase):
    pass


class StudentResponse(StudentBase):
    id: int
    picture: str | None = None

    class Config:
        from_attributes = True