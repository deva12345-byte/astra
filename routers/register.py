from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db

from controllers.register import register_controller
from schemas.register import RegisterSchema

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post("/register")
def register(
    user: RegisterSchema,
    db: Session = Depends(get_db)
):
    return register_controller(user, db)