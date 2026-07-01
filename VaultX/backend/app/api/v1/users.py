"""
VaultX Users API
"""

from typing import List

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.schemas.user import UserResponse, UserUpdate
from app.services.user_service import UserService

router = APIRouter()


# -----------------------------------------------------------------------------
# Get All Users
# -----------------------------------------------------------------------------

@router.get(
    "/",
    response_model=List[UserResponse],
    summary="Get all users",
)
def get_all_users(
    db: Session = Depends(get_db),
):
    service = UserService(db)
    return service.get_all_users()


# -----------------------------------------------------------------------------
# Get User By ID
# -----------------------------------------------------------------------------

@router.get(
    "/{user_id}",
    response_model=UserResponse,
    summary="Get user by ID",
)
def get_user(
    user_id: int,
    db: Session = Depends(get_db),
):
    service = UserService(db)
    return service.get_user(user_id)


# -----------------------------------------------------------------------------
# Update User
# -----------------------------------------------------------------------------

@router.put(
    "/{user_id}",
    response_model=UserResponse,
    summary="Update user",
)
def update_user(
    user_id: int,
    user_data: UserUpdate,
    db: Session = Depends(get_db),
):
    service = UserService(db)
    return service.update_user(
        user_id=user_id,
        user_data=user_data,
    )


# -----------------------------------------------------------------------------
# Delete User
# -----------------------------------------------------------------------------

@router.delete(
    "/{user_id}",
    status_code=status.HTTP_200_OK,
    summary="Delete user",
)
def delete_user(
    user_id: int,
    db: Session = Depends(get_db),
):
    service = UserService(db)
    return service.delete_user(user_id)