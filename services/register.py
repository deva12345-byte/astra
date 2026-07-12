# services/register_service.py

from sqlalchemy.orm import Session
from passlib.context import CryptContext

from models.register import User
from schemas.register import RegisterSchema

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)


def hash_password(password: str):
    return pwd_context.hash(password)


def register_user(db: Session, user: RegisterSchema):

    # Check email
    email_exists = db.query(User).filter(
        User.email == user.email
    ).first()

    if email_exists:
        return None

    # Check phone
    phone_exists = db.query(User).filter(
        User.phone == user.phone
    ).first()

    if phone_exists:
        return None

    # Create User
    new_user = User(
        name=user.name,
        email=user.email,
        phone=user.phone,
        password=hash_password(user.password),
        role=user.role
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        "id": new_user.id,
        "name": new_user.name,
        "email": new_user.email,
        "phone": new_user.phone,
        "role": new_user.role
    }