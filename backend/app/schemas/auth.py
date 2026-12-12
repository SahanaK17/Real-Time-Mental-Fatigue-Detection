#
# Missing schemas: UserResponse and UserUpdateRequest
#
from uuid import UUID

from pydantic import BaseModel, EmailStr


class UserResponse(BaseModel):
    id: UUID
    email: EmailStr
    username: str
    full_name: str
    role: str
    department: str | None = None
    job_title: str | None = None
    is_active: bool
    is_verified: bool

    model_config = {"from_attributes": True}


class ForgotPasswordRequest(BaseModel):
    email: EmailStr


class LoginResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str
    expires_in: int
    user: UserResponse


class RefreshTokenRequest(BaseModel):
    refresh_token: str


class ResetPasswordRequest(BaseModel):
    token: str
    new_password: str


class SignupRequest(BaseModel):
    email: EmailStr
    username: str
    password: str
    full_name: str
    role: str | None = None
    department: str | None = None
    job_title: str | None = None


class TokenResponse(BaseModel):
    access_token: str
    token_type: str
    expires_in: int | None = None


class UserUpdateRequest(BaseModel):
    full_name: str | None = None
    department: str | None = None
    job_title: str | None = None
    fatigue_threshold: float | None = None
    notification_preferences: dict | None = None
