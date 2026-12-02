# File Storage with S3 / MinIO — FastAPI

Individual assignment (Advanced Development, ISTAD) — **Thai Vathanak**.

A FastAPI application that stores files in a **MinIO** bucket (S3-compatible) using **boto3**.

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/files/upload` | Upload a file to the MinIO bucket |
| GET | `/files/{key}` | Download the file, or `?presigned=true` for a presigned URL |
| DELETE | `/files/{key}` | Delete a file from the bucket |

## Project structure

```
app/
├── main.py            # FastAPI app, lifespan (creates bucket), error handler
├── config.py          # Settings from .env (pydantic-settings)
├── routers/files.py   # APIRouter with the 3 endpoints
├── schemas/file.py    # Pydantic response models
└── services/storage.py# boto3 logic (upload, head, get, presign, delete)
docker-compose.yml     # MinIO service
requirements.txt
```

## Setup

```bash
git clone <your-repo-url> && cd file-storage-minio
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env

docker compose up -d          # starts MinIO (S3: :9000, console: :9001)
fastapi dev app/main.py       # or: uvicorn app.main:app --reload
```

- Swagger UI: http://localhost:8000/docs
- MinIO console: http://localhost:9001 (user `minioadmin` / password `minioadmin`)

The bucket (`uploads`) is created automatically at startup.

## Example requests

**Upload**
```bash
curl -X POST http://localhost:8000/files/upload -F "file=@./photo.png"
```
```json
{
  "key": "3f2a9c1b7d4e_photo.png",
  "filename": "photo.png",
  "content_type": "image/png",
  "size": 20480,
  "bucket": "uploads",
  "download_url": "http://localhost:9000/uploads/3f2a9c1b7d4e_photo.png?X-Amz-..."
}
```

**Download**
```bash
curl -OJ http://localhost:8000/files/3f2a9c1b7d4e_photo.png
```

**Presigned URL**
```bash
curl "http://localhost:8000/files/3f2a9c1b7d4e_photo.png?presigned=true&expires=600"
```

**Delete**
```bash
curl -X DELETE http://localhost:8000/files/3f2a9c1b7d4e_photo.png
```

## Validation & error handling

| Case | Status |
|------|--------|
| Missing `file` field | 422 |
| Empty file / no filename | 400 |
| File larger than `MAX_UPLOAD_MB` (default 10) | 413 |
| Key does not exist (GET / DELETE) | 404 |
| `expires` outside 60–604800 | 422 |
| MinIO not running | 503 |

## Configuration (`.env`)

See `.env.example`. `MINIO_PUBLIC_ENDPOINT` is the host written into presigned URLs — change it if clients reach MinIO via a different address than the API does.
