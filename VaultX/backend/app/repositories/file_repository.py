"""
VaultX File Repository
"""

from typing import Optional

from sqlalchemy.orm import Session

from app.models.file import File


class FileRepository:
    """
    Repository for file database operations.
    """

    def __init__(self, db: Session):
        self.db = db

    # -------------------------------------------------------------------------
    # Create File
    # -------------------------------------------------------------------------

    def create(self, file: File) -> File:
        self.db.add(file)
        self.db.commit()
        self.db.refresh(file)
        return file

    # -------------------------------------------------------------------------
    # Get File By ID
    # -------------------------------------------------------------------------

    def get_by_id(self, file_id: int) -> Optional[File]:
        return (
            self.db.query(File)
            .filter(
                File.id == file_id,
                File.is_deleted == False,
            )
            .first()
        )

    # -------------------------------------------------------------------------
    # Get All User Files
    # -------------------------------------------------------------------------

    def get_all(self, owner_id: int):
        return (
            self.db.query(File)
            .filter(
                File.owner_id == owner_id,
                File.is_deleted == False,
            )
            .order_by(File.created_at.desc())
            .all()
        )

    # -------------------------------------------------------------------------
    # Get Files By Folder
    # -------------------------------------------------------------------------

    def get_by_folder(
        self,
        owner_id: int,
        folder_id: int,
    ):
        return (
            self.db.query(File)
            .filter(
                File.owner_id == owner_id,
                File.folder_id == folder_id,
                File.is_deleted == False,
            )
            .order_by(File.created_at.desc())
            .all()
        )

    # -------------------------------------------------------------------------
    # Update File
    # -------------------------------------------------------------------------

    def update(self, file: File) -> File:
        self.db.commit()
        self.db.refresh(file)
        return file

    # -------------------------------------------------------------------------
    # Soft Delete
    # -------------------------------------------------------------------------

    def soft_delete(self, file: File) -> File:
        file.is_deleted = True
        self.db.commit()
        self.db.refresh(file)
        return file

    # -------------------------------------------------------------------------
    # Permanent Delete
    # -------------------------------------------------------------------------

    def delete(self, file: File) -> None:
        self.db.delete(file)
        self.db.commit()