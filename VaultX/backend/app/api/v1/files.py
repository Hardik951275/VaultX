"""
VaultX File API
"""

from typing import List, Optional

from fastapi import (
    APIRouter,
    Depends,
    File,
    Form,
    UploadFile,
    status,
)
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.schemas.file import (
    FileDeleteResponse,
    FileResponse,
    FileUpdate,
    FileUploadResponse,
)
from app.services.file_service import FileService

router = APIRouter()


# -----------------------------------------------------------------------------
# Upload File
# -----------------------------------------------------------------------------

@router.post(
    "/upload",
    response_model=FileUploadResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Upload File",
)
async def upload_file(
    file: UploadFile = File(...),
    folder_id: Optional[int] = Form(default=None),
    db: Session = Depends(get_db),
):
    """
    Temporary owner_id=1.
    JWT authentication will be added later.
    """

    service = FileService(db)

    uploaded = await service.upload_file(
        owner_id=1,
        folder_id=folder_id,
        upload_file=file,
    )

    return FileUploadResponse(
        message="File uploaded successfully.",
        file_id=uploaded.id,
    )


# -----------------------------------------------------------------------------
# Get All Files
# -----------------------------------------------------------------------------

@router.get(
    "/",
    response_model=List[FileResponse],
    summary="Get All Files",
)
def get_all_files(
    db: Session = Depends(get_db),
):

    service = FileService(db)

    return service.get_all_files(
        owner_id=1,
    )


# -----------------------------------------------------------------------------
# Get Files By Folder
# -----------------------------------------------------------------------------

@router.get(
    "/folder/{folder_id}",
    response_model=List[FileResponse],
    summary="Get Folder Files",
)
def get_folder_files(
    folder_id: int,
    db: Session = Depends(get_db),
):

    service = FileService(db)

    return service.get_folder_files(
        owner_id=1,
        folder_id=folder_id,
    )


# -----------------------------------------------------------------------------
# Get File
# -----------------------------------------------------------------------------

@router.get(
    "/{file_id}",
    response_model=FileResponse,
    summary="Get File",
)
def get_file(
    file_id: int,
    db: Session = Depends(get_db),
):

    service = FileService(db)

    return service.get_file(file_id)


# -----------------------------------------------------------------------------
# Update File
# -----------------------------------------------------------------------------

@router.put(
    "/{file_id}",
    response_model=FileResponse,
    summary="Update File",
)
def update_file(
    file_id: int,
    file_data: FileUpdate,
    db: Session = Depends(get_db),
):

    service = FileService(db)

    return service.update_file(
        file_id=file_id,
        file_data=file_data,
    )


# -----------------------------------------------------------------------------
# Move To Trash
# -----------------------------------------------------------------------------

@router.delete(
    "/{file_id}",
    response_model=FileDeleteResponse,
    summary="Move File To Trash",
)
def delete_file(
    file_id: int,
    db: Session = Depends(get_db),
):

    service = FileService(db)

    return service.delete_file(file_id)


# -----------------------------------------------------------------------------
# Permanent Delete
# -----------------------------------------------------------------------------

@router.delete(
    "/permanent/{file_id}",
    response_model=FileDeleteResponse,
    summary="Permanent Delete",
)
def permanent_delete(
    file_id: int,
    db: Session = Depends(get_db),
):

    service = FileService(db)

    return service.permanent_delete(file_id)