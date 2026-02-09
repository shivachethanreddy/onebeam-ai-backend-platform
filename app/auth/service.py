from uuid import uuid4
from passlib.context import CryptContext

from app.auth.models import User
from app.core.security import create_access_token
from app.core.logger import logger

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# In-memory user database (assignment requirement)
fake_users_db: dict[str, User] = {}


def hash_password(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(plain: str, hashed: str) -> bool:
    return pwd_context.verify(plain, hashed)


def create_user(email: str, password: str) -> User:
    if email in fake_users_db:
        raise ValueError("User already exists")

    user = User(
        id=str(uuid4()),
        email=email,
        hashed_password=hash_password(password)
    )

    fake_users_db[email] = user
    logger.info(f"User created: {email}")
    return user


def authenticate_user(email: str, password: str):
    user = fake_users_db.get(email)
    if not user:
        return None
    if not verify_password(password, user.hashed_password):
        return None
    return user


def login_user(user: User) -> str:
    token = create_access_token({"sub": user.id})
    logger.info(f"User login: {user.email}")
    return token


def get_user_by_id(user_id: str):
    for user in fake_users_db.values():
        if user.id == user_id:
            return user
    return None
