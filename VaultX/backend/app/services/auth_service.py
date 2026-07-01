"""
VaultX Authentication Service
"""

from sqlalchemy.orm import Session

from app.core.exceptions import VaultXException
from app.core.security import (
    create_access_token,
    hash_password,
    verify_password,
)
from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.schemas.user import Token, UserCreate


class AuthService:
    """
    Authentication business logic.
    """

    def __init__(self, db: Session):
        self.repository = UserRepository(db)

    # ------------------------------------------------------------------
    # Register User
    # ------------------------------------------------------------------

    def register(self, user_data: UserCreate) -> User:

        # Check email
        if self.repository.get_by_email(user_data.email):
            raise VaultXException(
                message="Email already exists.",
                status_code=400,
            )

        # Check username
        if self.repository.get_by_username(user_data.username):
            raise VaultXException(
                message="Username already exists.",
                status_code=400,
            )

        # Create User
        user = User(
            username=user_data.username,
            email=user_data.email,
            password_hash=hash_password(user_data.password),
            first_name=user_data.first_name,
            last_name=user_data.last_name,
        )

        return self.repository.create(user)

    # ------------------------------------------------------------------
    # Login
    # ------------------------------------------------------------------

    def login(
        self,
        email: str,
        password: str,
    ) -> Token:

        user = self.repository.get_by_email(email)

        if user is None:
            raise VaultXException(
                message="Invalid email or password.",
                status_code=401,
            )

        if not verify_password(password, user.password_hash):
            raise VaultXException(
                message="Invalid email or password.",
                status_code=401,
            )

        access_token = create_access_token(
            subject=str(user.id),
        )

        return Token(
            access_token=access_token,
            token_type="bearer",
        )
        