"""
VaultX User Service
"""

from sqlalchemy.orm import Session

from app.core.exceptions import VaultXException
from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.schemas.user import UserUpdate


class UserService:
    """
    User business logic.
    """

    def __init__(self, db: Session):
        self.repository = UserRepository(db)

    # ------------------------------------------------------------------
    # Get Current User
    # ------------------------------------------------------------------

    def get_user(self, user_id: int) -> User:
        user = self.repository.get_by_id(user_id)

        if user is None:
            raise VaultXException(
                message="User not found.",
                status_code=404,
            )

        return user

    # ------------------------------------------------------------------
    # Get All Users
    # ------------------------------------------------------------------

    def get_all_users(self):
        return self.repository.get_all()

    # ------------------------------------------------------------------
    # Update User
    # ------------------------------------------------------------------

    def update_user(
        self,
        user_id: int,
        user_data: UserUpdate,
    ) -> User:

        user = self.get_user(user_id)

        update_data = user_data.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(user, key, value)

        return self.repository.update(user)

    # ------------------------------------------------------------------
    # Delete User
    # ------------------------------------------------------------------

    def delete_user(self, user_id: int):

        user = self.get_user(user_id)

        self.repository.delete(user)

        return {
            "success": True,
            "message": "User deleted successfully."
        }