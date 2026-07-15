from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db

from schemas.user_login import UserLoginSchema
from controllers.user_login import login_controller


router = APIRouter(
    prefix="/auth",
    tags=["Auth"]
)


@router.post("/login")
def login(
    user: UserLoginSchema,
    db: Session = Depends(get_db)
):

    return login_controller(
        user,
        db
    )