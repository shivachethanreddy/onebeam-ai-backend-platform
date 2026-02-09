from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from app.auth.models import UserCreate, UserLogin, TokenResponse
from app.auth.service import (
    create_user,
    authenticate_user,
    login_user,
    get_user_by_id,
)
from app.core.security import decode_token

router = APIRouter()
security = HTTPBearer()


@router.post("/signup", response_model=TokenResponse)
def signup(data: UserCreate):
    try:
        user = create_user(data.email, data.password)
        token = login_user(user)
        return TokenResponse(access_token=token)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/login", response_model=TokenResponse)
def login(data: UserLogin):
    user = authenticate_user(data.email, data.password)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = login_user(user)
    return TokenResponse(access_token=token)



