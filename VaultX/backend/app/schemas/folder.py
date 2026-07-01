"""
VaultX Folder Schemas
"""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


# -----------------------------------------------------------------------------
# Base Schema
# -----------------------------------------------------------------------------

class FolderBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=150)
    description: Optional[str] = Field(default=None, max_length=500)
    color: Optional[str] = Field(default=None, max_length=20)
    icon: Optional[str] = Field(default=None, max_length=50)


# -----------------------------------------------------------------------------
# Create Folder
# -----------------------------------------------------------------------------

class FolderCreate(FolderBase):
    pass


# -----------------------------------------------------------------------------
# Update Folder
# -----------------------------------------------------------------------------

class FolderUpdate(BaseModel):
    name: Optional[str] = Field(default=None, min_length=1, max_length=150)
    description: Optional[str] = Field(default=None, max_length=500)
    color: Optional[str] = Field(default=None, max_length=20)
    icon: Optional[str] = Field(default=None, max_length=50)
    is_favorite: Optional[bool] = None
    is_locked: Optional[bool] = None


# -----------------------------------------------------------------------------
# Folder Response
# -----------------------------------------------------------------------------

class FolderResponse(FolderBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    owner_id: int
    is_favorite: bool
    is_locked: bool
    created_at: datetime
    updated_at: datetime