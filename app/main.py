import logging
from contextlib import asynccontextmanager

from botocore.exceptions import BotoCoreError, ClientError
from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse

from app.routers import files
from app.services import storage

logger = logging.getLogger("uvicorn.error")


@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        storage.ensure_bucket()
    except Exception as e:  # keep /docs available even if MinIO is down
        logger.warning("Could not reach MinIO at startup: %s", e)
    yield


app = FastAPI(
    title="File Storage API (MinIO / S3)",
    description="Upload, download (or presign) and delete files in a MinIO bucket using boto3.",
    version="1.0.0",
    lifespan=lifespan,
)

app.include_router(files.router)


@app.exception_handler(BotoCoreError)
@app.exception_handler(ClientError)
async def storage_error_handler(request: Request, exc: Exception):
    logger.error("Storage error: %s", exc)
    return JSONResponse(
        status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
        content={"detail": "Storage service unavailable. Is MinIO running?"},
    )


@app.get("/", include_in_schema=False)
def root():
    return {"message": "File Storage API", "docs": "/docs"}
