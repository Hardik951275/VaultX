"""
VaultX File Service
"""

import hashlib
import os
import uuid

from fastapi import UploadFile
from sqlalchemy.orm import Session

from app.core.exceptions import VaultXException
from app.models.file import File
from app.repositories.file_repository import FileRepository
from app.schemas.file import FileUpdate


class FileService:
    """
    File business logic.
    """

    def __init__(self, db: Session):
        self.repository = FileRepository(db)

    # -------------------------------------------------------------------------
    # Upload File
    # -------------------------------------------------------------------------

    async def upload_file(
        self,
        owner_id: int,
        folder_id: int | None,
        upload_file: UploadFile,
    ) -> File:

        file_bytes = await upload_file.read()

        sha256_hash = hashlib.sha256(file_bytes).hexdigest()

        extension = os.path.splitext(upload_file.filename)[1]

        storage_name = (
            f"{uuid.uuid4().hex}{extension}"
        )

        storage_path = (
            f"vault/{owner_id}/{storage_name}"
        )

        file = File(
            name=os.path.splitext(upload_file.filename)[0],
            original_name=upload_file.filename,
            extension=extension,
            mime_type=upload_file.content_type,
            storage_name=storage_name,
            storage_path=storage_path,
            file_size=len(file_bytes),
            sha256_hash=sha256_hash,
            owner_id=owner_id,
            folder_id=folder_id,
            is_encrypted=False,
        )

        # Later:
        # AES Encryption
        # Upload to MinIO

        return self.repository.create(file)

    # -------------------------------------------------------------------------
    # Get File
    # -------------------------------------------------------------------------

    def get_file(
        self,
        file_id: int,
    ) -> File:

        file = self.repository.get_by_id(file_id)

        if file is None:
            raise VaultXException(
                message="File not found.",
                status_code=404,
            )

        return file

    # -------------------------------------------------------------------------
    # Get All Files
    # -------------------------------------------------------------------------

    def get_all_files(
        self,
        owner_id: int,
    ):
        return self.repository.get_all(owner_id)

    # -------------------------------------------------------------------------
    # Get Folder Files
    # -------------------------------------------------------------------------

    def get_folder_files(
        self,
        owner_id: int,
        folder_id: int,
    ):
        return self.repository.get_by_folder(
            owner_id,
            folder_id,
        )

    # -------------------------------------------------------------------------
    # Update File
    # -------------------------------------------------------------------------

    def update_file(
        self,
        file_id: int,
        file_data: FileUpdate,
    ) -> File:

        file = self.get_file(file_id)

        update_data = file_data.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():
            setattr(file, key, value)

        return self.repository.update(file)

    # -------------------------------------------------------------------------
    # Soft Delete
    # -------------------------------------------------------------------------

    def delete_file(
        self,
        file_id: int,
    ):

        file = self.get_file(file_id)

        self.repository.soft_delete(file)

        return {
            "success": True,
            "message": "File moved to trash."
        }

    # -------------------------------------------------------------------------
    # Permanent Delete
    # -------------------------------------------------------------------------

    def permanent_delete(
        self,
        file_id: int,
    ):

        file = self.get_file(file_id)

        self.repository.delete(file)

        return {
            "success": True,
            "message": "File permanently deleted."
        }