import bcrypt
import hashlib
from sqlalchemy.orm import Session

from models.register import User
from schemas.register import RegisterSchema


def hash_password(password: str) -> str:
    # Mitigate the 72-byte restriction by pre-hashing with SHA-256
    sha256_password = hashlib.sha256(password.encode("utf-8")).hexdigest()
    
    # Generate secure bcrypt hash natively
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(sha256_password.encode("utf-8"), salt)
    
    return hashed.decode("utf-8")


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
