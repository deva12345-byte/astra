from pydantic import BaseModel, EmailStr,Field


class RegisterSchema(BaseModel):
    name: str
    email: EmailStr
    phone: str
    password:  str = Field(..., min_length=6)
    role: str = "user"