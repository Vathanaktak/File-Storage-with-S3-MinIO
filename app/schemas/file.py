from pydantic import BaseModel, Field


class FileUploadResponse(BaseModel):
    key: str = Field(description="Object key in the bucket", examples=["3f2a9c_report.pdf"])
    filename: str = Field(description="Original filename", examples=["report.pdf"])
    content_type: str = Field(examples=["application/pdf"])
    size: int = Field(description="Size in bytes", examples=[20480])
    bucket: str
    download_url: str = Field(description="Presigned URL to download the file")


class PresignedUrlResponse(BaseModel):
    key: str
    url: str
    expires_in: int = Field(description="Seconds until the URL expires")


class DeleteResponse(BaseModel):
    key: str
    deleted: bool = True
    message: str = "File deleted successfully"
