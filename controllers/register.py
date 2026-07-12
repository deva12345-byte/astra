# controllers/register.py

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from schemas.register import RegisterSchema
from services.register import register_user


def register_controller(
    user: RegisterSchema,
    db: Session
):
    """
    Register New User
    """

    try:

        new_user = register_user(db, user)

        if not new_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email or Phone number already exists"
            )

        return {
            "status": True,
            "message": "User registered successfully",
            "data": new_user
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )