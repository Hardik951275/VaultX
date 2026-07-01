"""
VaultX User Repository
"""

from typing import Optional

from sqlalchemy.orm import Session

from app.models.user import User


class UserRepository:
    """
    Repository for user database operations.
    """

    def __init__(self, db: Session):
        self.db = db

    # -------------------------------------------------------------------------
    # Create User
    # -------------------------------------------------------------------------

    def create(self, user: User) -> User:
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user

    # -------------------------------------------------------------------------
    # Get By ID
    # -------------------------------------------------------------------------

    def get_by_id(self, user_id: int) -> Optional[User]:
        return (
            self.db.query(User)
            .filter(User.id == user_id)
            .first()
        )

    # -------------------------------------------------------------------------
    # Get By Email
    # -------------------------------------------------------------------------

    def get_by_email(self, email: str) -> Optional[User]:
        return (
            self.db.query(User)
            .filter(User.email == email)
            .first()
        )

    # -------------------------------------------------------------------------
    # Get By Username
    # -------------------------------------------------------------------------

    def get_by_username(self, username: str) -> Optional[User]:
        return (
            self.db.query(User)
            .filter(User.username == username)
            .first()
        )

    # -------------------------------------------------------------------------
    # Get All Users
    # -------------------------------------------------------------------------

    def get_all(self):
        return (
            self.db.query(User)
            .order_by(User.id.desc())
            .all()
        )

    # -------------------------------------------------------------------------
    # Update User
    # -------------------------------------------------------------------------

    def update(self, user: User) -> User:
        self.db.commit()
        self.db.refresh(user)
        return user

    # -------------------------------------------------------------------------
    # Delete User
    # -------------------------------------------------------------------------

    def delete(self, user: User) -> None:
        self.db.delete(user)
        self.db.commit()