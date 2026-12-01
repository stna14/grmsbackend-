import os
import shutil
import uuid
import mimetypes

from fastapi import APIRouter, UploadFile, File, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.models.user import User
from app.core.config import settings

router = APIRouter(prefix="/uploads", tags=["Uploads"])

# Allowed MIME types
ALLOWED_MIME_TYPES = {
    "image/jpeg",
    "image/png",
    "application/pdf",
}

# Allowed file extensions
ALLOWED_EXTENSIONS = {
    ".jpg", ".jpeg", ".png", ".pdf"
}

MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB


# ============================================================
# R2 CLIENT (lazy-loaded)
# ============================================================

def _get_r2_client():
    """
    Returns a boto3 S3 client pointed at Cloudflare R2, or None
    if R2 isn't configured. Called only when R2 is needed.
    """
    if not (
        settings.R2_ACCESS_KEY_ID
        and settings.R2_SECRET_ACCESS_KEY
        and settings.R2_ENDPOINT_URL
    ):
        return None

    try:
        import boto3
        from botocore.config import Config

        client = boto3.client(
            "s3",
            endpoint_url=settings.R2_ENDPOINT_URL,
            aws_access_key_id=settings.R2_ACCESS_KEY_ID,
            aws_secret_access_key=settings.R2_SECRET_ACCESS_KEY,
            config=Config(signature_version="s3v4"),
            region_name="auto",
        )
        return client
    except Exception as e:
        print(f"⚠️ R2 client init failed: {e}")
        return None


def _clean_public_base_url() -> str:
    """
    Sanitize R2_PUBLIC_URL against accidental characters that
    may be introduced via the environment (parentheses, quotes,
    whitespace, trailing slashes).

    This makes the code resilient no matter how the env var was
    entered on Render.
    """
    raw = (settings.R2_PUBLIC_URL or "").strip()

    # Strip surrounding quotes (single or double)
    raw = raw.strip("'").strip('"')

    # Strip surrounding parentheses (single or multiple layers)
    while raw.startswith("(") and raw.endswith(")"):
        raw = raw[1:-1].strip()

    # Trim any remaining whitespace
    raw = raw.strip()

    # Remove trailing slashes
    raw = raw.rstrip("/")

    return raw


def _upload_to_r2(
    file_bytes: bytes,
    key: str,
    content_type: str,
) -> str | None:
    """
    Upload bytes to R2 under the given key.
    Returns the public URL if successful, else None.
    """
    client = _get_r2_client()
    if not client:
        return None

    try:
        client.put_object(
            Bucket=settings.R2_BUCKET_NAME,
            Key=key,
            Body=file_bytes,
            ContentType=content_type,
        )

        # Build public URL using sanitized base
        base = _clean_public_base_url()
        clean_key = key.lstrip("/")
        return f"{base}/{clean_key}"
    except Exception as e:
        print(f"⚠️ R2 upload failed: {e}")
        return None


# ============================================================
# UPLOAD ENDPOINT
# ============================================================

@router.post("/employee", status_code=status.HTTP_201_CREATED)
async def upload_employee_file(
    file: UploadFile | None = File(None),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Upload a file for any authenticated user (employee, employer, admin).

    Strategy:
      1. Try uploading to Cloudflare R2 (permanent storage).
      2. If R2 isn't configured or fails, fall back to local disk
         (temporary — files vanish on Render redeploy).
    """
    if file is None:
        return {
            "file_path": None,
            "filename": None,
            "size": 0,
            "content_type": None,
            "message": "No file uploaded",
        }

    # ---------- Validate extension ----------
    file_extension = (
        os.path.splitext(file.filename)[1].lower() if file.filename else ""
    )

    is_valid_mime = file.content_type in ALLOWED_MIME_TYPES
    is_valid_extension = file_extension in ALLOWED_EXTENSIONS

    if not is_valid_mime and not is_valid_extension:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid file type. Allowed: {', '.join(ALLOWED_MIME_TYPES)}",
        )

    # ---------- Read bytes + validate size ----------
    file.file.seek(0, 2)
    file_size = file.file.tell()
    file.file.seek(0)

    if file_size > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"File too large. Max size: {MAX_FILE_SIZE // (1024*1024)}MB",
        )

    file_bytes = file.file.read()
    file.file.seek(0)

    # ---------- Determine content type ----------
    if file.content_type in ALLOWED_MIME_TYPES:
        content_type = file.content_type
    else:
        fallback = {
            ".jpg": "image/jpeg",
            ".jpeg": "image/jpeg",
            ".png": "image/png",
            ".pdf": "application/pdf",
        }
        content_type = fallback.get(file_extension, "application/octet-stream")

    # ---------- Generate key ----------
    unique_filename = f"{uuid.uuid4()}{file_extension}"
    # Key used in R2 (and mirrored on local disk)
    r2_key = f"employee/{current_user.id}/{unique_filename}"

    # ---------- Try R2 first ----------
    public_url = _upload_to_r2(file_bytes, r2_key, content_type)

    if public_url:
        return {
            "file_path": public_url,      # absolute URL
            "filename": file.filename,
            "size": file_size,
            "content_type": content_type,
            "storage": "r2",
            "message": "File uploaded to Cloudflare R2",
        }

    # ---------- Fallback: local disk ----------
    print("⚠️ Falling back to local disk storage (R2 unavailable)")

    user_dir = os.path.join(
        settings.UPLOAD_DIR, "employee", str(current_user.id)
    )
    os.makedirs(user_dir, exist_ok=True)

    local_path = os.path.join(user_dir, unique_filename)

    try:
        with open(local_path, "wb") as buffer:
            buffer.write(file_bytes)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to save file: {str(e)}",
        )

    # Relative path — frontend prepends API_URL
    relative_path = f"uploads/employee/{current_user.id}/{unique_filename}"

    return {
        "file_path": relative_path,
        "filename": file.filename,
        "size": file_size,
        "content_type": content_type,
        "storage": "local",
        "message": "File saved locally (temporary — R2 not configured)",
    }