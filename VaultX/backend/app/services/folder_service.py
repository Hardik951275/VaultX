"""
VaultX Folder Service
"""

from sqlalchemy.orm import Session

from app.core.exceptions import VaultXException
from app.models.folder import Folder
from app.repositories.folder_repository import FolderRepository
from app.schemas.folder import FolderCreate, FolderUpdate


class FolderService:
    """
    Folder business logic.
    """

    def __init__(self, db: Session):
        self.repository = FolderRepository(db)

    # -------------------------------------------------------------------------
    # Create Folder
    # -------------------------------------------------------------------------

    def create_folder(
        self,
        owner_id: int,
        folder_data: FolderCreate,
    ) -> Folder:

        existing_folder = self.repository.get_by_name(
            owner_id=owner_id,
            name=folder_data.name,
        )

        if existing_folder:
            raise VaultXException(
                message="Folder with this name already exists.",
                status_code=400,
            )

        folder = Folder(
            name=folder_data.name,
            description=folder_data.description,
            color=folder_data.color,
            icon=folder_data.icon,
            owner_id=owner_id,
        )

        return self.repository.create(folder)

    # -------------------------------------------------------------------------
    # Get Folder
    # -------------------------------------------------------------------------

    def get_folder(
        self,
        folder_id: int,
    ) -> Folder:

        folder = self.repository.get_by_id(folder_id)

        if folder is None:
            raise VaultXException(
                message="Folder not found.",
                status_code=404,
            )

        return folder

    # -------------------------------------------------------------------------
    # Get All Folders
    # -------------------------------------------------------------------------

    def get_all_folders(
        self,
        owner_id: int,
    ):
        return self.repository.get_all(owner_id)

    # -------------------------------------------------------------------------
    # Update Folder
    # -------------------------------------------------------------------------

    def update_folder(
        self,
        folder_id: int,
        folder_data: FolderUpdate,
    ) -> Folder:

        folder = self.get_folder(folder_id)

        update_data = folder_data.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(folder, key, value)

        return self.repository.update(folder)

    # -------------------------------------------------------------------------
    # Delete Folder
    # -------------------------------------------------------------------------

    def delete_folder(
        self,
        folder_id: int,
    ):

        folder = self.get_folder(folder_id)

        self.repository.delete(folder)

        return {
            "success": True,
            "message": "Folder deleted successfully."
        }