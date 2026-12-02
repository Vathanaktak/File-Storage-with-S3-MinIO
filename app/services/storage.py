"""Thin wrapper around boto3 for S3-compatible storage (MinIO)."""
import logging
import re
import uuid
from functools import lru_cache
from typing import BinaryIO
from urllib.parse import quote, unquote

import boto3
from botocore.client import Config
from botocore.exceptions import ClientError

from app.config import get_settings

logger = logging.getLogger(__name__)


class FileNotFoundInStorage(Exception):
    pass


def _make_client(endpoint: str):
    s = get_settings()
    return boto3.client(
        "s3",
        endpoint_url=endpoint,
        aws_access_key_id=s.minio_access_key,
        aws_secret_access_key=s.minio_secret_key,
        region_name=s.minio_region,
        config=Config(signature_version="s3v4", s3={"addressing_style": "path"}),
    )


@lru_cache
def get_client():
    return _make_client(get_settings().minio_endpoint)


@lru_cache
def get_presign_client():
    # Presigned URLs embed the host, so sign with the publicly reachable endpoint.
    return _make_client(get_settings().minio_public_endpoint)


def ensure_bucket() -> None:
    client, bucket = get_client(), get_settings().minio_bucket
    try:
        client.head_bucket(Bucket=bucket)
    except ClientError:
        client.create_bucket(Bucket=bucket)
        logger.info("Created bucket %s", bucket)


def safe_filename(name: str) -> str:
    name = name.replace("\\", "/").split("/")[-1]
    name = re.sub(r"[^A-Za-z0-9._-]", "_", name).strip("._") or "file"
    return name[:100]


def upload_file(fileobj: BinaryIO, filename: str, content_type: str) -> tuple[str, int]:
    """Upload a file object and return (key, size)."""
    key = f"{uuid.uuid4().hex[:12]}_{safe_filename(filename)}"
    client = get_client()
    client.upload_fileobj(
        fileobj,
        get_settings().minio_bucket,
        key,
        ExtraArgs={
            "ContentType": content_type,
            "Metadata": {"original-filename": quote(filename)},
        },
    )
    size = client.head_object(Bucket=get_settings().minio_bucket, Key=key)["ContentLength"]
    return key, size


def head(key: str) -> dict:
    try:
        return get_client().head_object(Bucket=get_settings().minio_bucket, Key=key)
    except ClientError as e:
        if e.response["Error"]["Code"] in ("404", "NoSuchKey", "NotFound"):
            raise FileNotFoundInStorage(key) from e
        raise


def original_name(meta: dict, fallback: str) -> str:
    stored = meta.get("Metadata", {}).get("original-filename")
    return unquote(stored) if stored else fallback


def get_object(key: str) -> dict:
    try:
        return get_client().get_object(Bucket=get_settings().minio_bucket, Key=key)
    except ClientError as e:
        if e.response["Error"]["Code"] in ("404", "NoSuchKey", "NotFound"):
            raise FileNotFoundInStorage(key) from e
        raise


def presigned_url(key: str, expires: int | None = None) -> str:
    s = get_settings()
    return get_presign_client().generate_presigned_url(
        "get_object",
        Params={"Bucket": s.minio_bucket, "Key": key},
        ExpiresIn=expires or s.presigned_expires_seconds,
    )


def delete_object(key: str) -> None:
    head(key)  # raises FileNotFoundInStorage -> 404 (S3 delete itself is idempotent)
    get_client().delete_object(Bucket=get_settings().minio_bucket, Key=key)
