import os
from urllib.parse import quote

from fastapi import APIRouter, File, HTTPException, Query, UploadFile, status
from fastapi.responses import StreamingResponse

from app.config import get_settings
from app.schemas.file import DeleteResponse, FileUploadResponse, PresignedUrlResponse
from app.services import storage

router = APIRouter(prefix="/files", tags=["Files"])


@router.post(
    "/upload",
    response_model=FileUploadResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Upload a file to the MinIO bucket",
)
def upload_file(file: UploadFile = File(..., description="File to upload")):
    settings = get_settings()

    if not file.filename:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "Filename is required")

    # Measure size without loading the whole file into memory
    file.file.seek(0, os.SEEK_END)
    size = file.file.tell()
    file.file.seek(0)

    if size == 0:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "Uploaded file is empty")
    if size > settings.max_upload_bytes:
        raise HTTPException(
            status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            f"File too large. Maximum size is {settings.max_upload_mb} MB",
        )

    content_type = file.content_type or "application/octet-stream"
    key, stored_size = storage.upload_file(file.file, file.filename, content_type)

    return FileUploadResponse(
        key=key,
        filename=file.filename,
        content_type=content_type,
        size=stored_size,
        bucket=settings.minio_bucket,
        download_url=storage.presigned_url(key),
    )


@router.get(
    "/{key:path}",
    response_model=None,
    summary="Download a file or get a presigned URL",
    responses={
        200: {"description": "File stream, or a presigned URL when `presigned=true`"},
        404: {"description": "File not found"},
    },
)
def get_file(
    key: str,
    presigned: bool = Query(False, description="Return a presigned URL instead of the file"),
    expires: int = Query(3600, ge=60, le=604800, description="Presigned URL lifetime (seconds)"),
):
    try:
        meta = storage.head(key)
    except storage.FileNotFoundInStorage:
        raise HTTPException(status.HTTP_404_NOT_FOUND, f"File '{key}' not found")

    if presigned:
        return PresignedUrlResponse(key=key, url=storage.presigned_url(key, expires), expires_in=expires)

    obj = storage.get_object(key)
    filename = storage.original_name(meta, key)
    return StreamingResponse(
        obj["Body"].iter_chunks(chunk_size=64 * 1024),
        media_type=meta.get("ContentType", "application/octet-stream"),
        headers={
            "Content-Disposition": f"attachment; filename*=UTF-8''{quote(filename)}",
            "Content-Length": str(meta["ContentLength"]),
        },
    )


@router.delete(
    "/{key:path}",
    response_model=DeleteResponse,
    summary="Delete a file from the bucket",
    responses={404: {"description": "File not found"}},
)
def delete_file(key: str):
    try:
        storage.delete_object(key)
    except storage.FileNotFoundInStorage:
        raise HTTPException(status.HTTP_404_NOT_FOUND, f"File '{key}' not found")
    return DeleteResponse(key=key)
