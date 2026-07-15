from pydantic import BaseModel


class UserLoginSchema(BaseModel):
    phone:str
    password:str