"""
VaultX Authentication API
"""

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.schemas.user import (
    UserCreate,
    UserLogin,
    UserResponse,
    Token,
)
from app.services.auth_service import AuthService

router = APIRouter()


# -----------------------------------------------------------------------------
# Register
# -----------------------------------------------------------------------------

@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Register a new user",
)
def register(
    user: UserCreate,
    db: Session = Depends(get_db),
):
    auth_service = AuthService(db)
    return auth_service.register(user)


# -----------------------------------------------------------------------------
# Login
# -----------------------------------------------------------------------------

@router.post(
    "/login",
    response_model=Token,
    summary="Login user",
)
def login(
    user: UserLogin,
    db: Session = Depends(get_db),
):
    auth_service = AuthService(db)

    return auth_service.login(
        email=user.email,
        password=user.password,
    )