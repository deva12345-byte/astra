from sqlalchemy.orm import Session

from models.user_login import User
from services.user_login import verify_password



def login_controller(
    user,
    db: Session
):

    db_user = db.query(User).filter(
        User.phone == user.phone
    ).first()


    if not db_user:
        return {
            "status":False,
            "message":"Phone not found"
        }


    if not verify_password(
        user.password,
        db_user.password
    ):
        return {
            "status":False,
            "message":"Wrong password"
        }


    return {
        "status":True,
        "message":"Login success",
        "user_id":db_user.id
    }