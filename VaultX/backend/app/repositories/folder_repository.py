"""
VaultX Folder Repository
"""

from typing import Optional

from sqlalchemy.orm import Session

from app.models.folder import Folder


class FolderRepository:
    """
    Repository for folder database operations.
    """

    def __init__(self, db: Session):
        self.db = db

    # -------------------------------------------------------------------------
    # Create Folder
    # -------------------------------------------------------------------------

    def create(self, folder: Folder) -> Folder:
        self.db.add(folder)
        self.db.commit()
        self.db.refresh(folder)
        return folder

    # -------------------------------------------------------------------------
    # Get Folder By ID
    # -------------------------------------------------------------------------

    def get_by_id(self, folder_id: int) -> Optional[Folder]:
        return (
            self.db.query(Folder)
            .filter(Folder.id == folder_id)
            .first()
        )

    # -------------------------------------------------------------------------
    # Get Folder By Name
    # -------------------------------------------------------------------------

    def get_by_name(
        self,
        owner_id: int,
        name: str,
    ) -> Optional[Folder]:
        return (
            self.db.query(Folder)
            .filter(
                Folder.owner_id == owner_id,
                Folder.name == name,
            )
            .first()
        )

    # -------------------------------------------------------------------------
    # Get All User Folders
    # -------------------------------------------------------------------------

    def get_all(self, owner_id: int):
        return (
            self.db.query(Folder)
            .filter(Folder.owner_id == owner_id)
            .order_by(Folder.created_at.desc())
            .all()
        )

    # -------------------------------------------------------------------------
    # Update Folder
    # -------------------------------------------------------------------------

    def update(self, folder: Folder) -> Folder:
        self.db.commit()
        self.db.refresh(folder)
        return folder

    # -------------------------------------------------------------------------
    # Delete Folder
    # -------------------------------------------------------------------------

    def delete(self, folder: Folder) -> None:
        self.db.delete(folder)
        self.db.commit()
        