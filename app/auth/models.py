from pydantic import BaseModel, EmailStr


# Stored user object
class User(BaseModel):
    id: str
    email: EmailStr
    hashed_password: str


# Request models
class UserCreate(BaseModel):
    email: EmailStr
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


# Response model
class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
