from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from pydantic import BaseModel, EmailStr

from security import generate_access_token, verify_access_token

router = APIRouter()
bearer_scheme = HTTPBearer()


# --- Schemas ---
class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class RefreshTokenRequest(BaseModel):
    refresh_token: str


# --- Dependency to Verify Access Token ---
def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
):
    payload = verify_access_token(credentials.credentials)
    if not payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired access token",
        )
    return payload


# --- Home & Health Routes ---
@router.get("/", tags=["Home"])
def home():
    return {"message": "Welcome to MY AI Chatbot API", "status": "connected"}


@router.get("/health", tags=["Health"])
def health_check():
    return {"status": "healthy"}


# --- Authentication Routes ---
@router.post("/auth/register", tags=["Authentication"])
def register(payload: LoginRequest):
    return {
        "message": "User registered successfully",
        "email": payload.email,
    }


@router.post("/auth/login", tags=["Authentication"])
def login_route(payload: LoginRequest):
    access_token = generate_access_token(subject=payload.email)
    refresh_token = generate_access_token(subject=payload.email, expires_in=86400)
    return {
        "message": "Login successful",
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer",
        "email": payload.email,
    }


@router.post("/auth/refresh", tags=["Authentication"])
def refresh_token_route(payload: RefreshTokenRequest):
    decoded = verify_access_token(payload.refresh_token)
    if not decoded:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired refresh token",
        )
    new_access_token = generate_access_token(subject=decoded["sub"])
    return {
        "message": "Token refreshed successfully",
        "access_token": new_access_token,
        "token_type": "bearer",
    }


@router.get("/auth/me", tags=["Authentication"])
def verify_user_route(current_user: dict = Depends(get_current_user)):
    return {
        "message": "Access token verified successfully",
        "user": current_user,
    }