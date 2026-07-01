"""
VaultX File Schemas
"""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict


# -----------------------------------------------------------------------------
# Upload Response
# -----------------------------------------------------------------------------

class FileUploadResponse(BaseModel):
    message: str
    file_id: int


# -----------------------------------------------------------------------------
# File Response
# -----------------------------------------------------------------------------

class FileResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    original_name: str
    extension: str
    mime_type: str
    storage_name: str
    storage_path: str
    file_size: int
    sha256_hash: str

    is_encrypted: bool
    is_favorite: bool
    is_deleted: bool

    owner_id: int
    folder_id: Optional[int]

    created_at: datetime
    updated_at: datetime


# -----------------------------------------------------------------------------
# Update File
# -----------------------------------------------------------------------------

class FileUpdate(BaseModel):
    name: Optional[str] = None
    folder_id: Optional[int] = None
    is_favorite: Optional[bool] = None


# -----------------------------------------------------------------------------
# Delete Response
# -----------------------------------------------------------------------------

class FileDeleteResponse(BaseModel):
    success: bool
    message: str
    