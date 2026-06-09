from fastapi import APIRouter, HTTPException, UploadFile, File, status
from typing import List
import boto3
from botocore.exceptions import ClientError
import os
import uuid
from datetime import datetime

router = APIRouter()

MINIO_ENDPOINT = os.getenv("MINIO_ENDPOINT", "minio:9000")
MINIO_ACCESS_KEY = os.getenv("MINIO_ACCESS_KEY", "minioadmin")
MINIO_SECRET_KEY = os.getenv("MINIO_SECRET_KEY", "minioadmin")
MINIO_BUCKET = os.getenv("MINIO_BUCKET", "collectorplace-images")
MINIO_PUBLIC_URL = os.getenv("MINIO_PUBLIC_URL", "http://localhost:20000/media")

ALLOWED_TYPES = {"image/jpeg", "image/png", "image/webp", "image/gif"}
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB


def get_s3_client():
    return boto3.client(
        "s3",
        endpoint_url=f"http://{MINIO_ENDPOINT}",
        aws_access_key_id=MINIO_ACCESS_KEY,
        aws_secret_access_key=MINIO_SECRET_KEY,
        region_name="us-east-1",
    )


def ensure_bucket_exists(s3_client):
    try:
        s3_client.head_bucket(Bucket=MINIO_BUCKET)
    except ClientError:
        s3_client.create_bucket(Bucket=MINIO_BUCKET)
        s3_client.put_bucket_policy(
            Bucket=MINIO_BUCKET,
            Policy="""{
                "Version": "2012-10-17",
                "Statement": [{
                    "Effect": "Allow",
                    "Principal": {"AWS": ["*"]},
                    "Action": ["s3:GetObject"],
                    "Resource": ["arn:aws:s3:::%s/*"]
                }]
            }""" % MINIO_BUCKET,
        )


@router.post("/images", status_code=status.HTTP_201_CREATED)
async def upload_images(files: List[UploadFile] = File(...)):
    if not files:
        raise HTTPException(status_code=400, detail="No files provided")

    if len(files) > 10:
        raise HTTPException(status_code=400, detail="Maximum 10 files per upload")

    s3_client = get_s3_client()
    ensure_bucket_exists(s3_client)

    uploaded_urls = []

    for file in files:
        if file.content_type not in ALLOWED_TYPES:
            raise HTTPException(
                status_code=400,
                detail=f"File type '{file.content_type}' not allowed. Use JPEG, PNG, WebP, or GIF.",
            )

        contents = await file.read()

        if len(contents) > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=400,
                detail=f"File '{file.filename}' exceeds 10MB limit.",
            )

        ext = file.filename.rsplit(".", 1)[-1] if "." in file.filename else "jpg"
        date_prefix = datetime.utcnow().strftime("%Y/%m/%d")
        object_key = f"{date_prefix}/{uuid.uuid4().hex}.{ext}"

        s3_client.put_object(
            Bucket=MINIO_BUCKET,
            Key=object_key,
            Body=contents,
            ContentType=file.content_type,
        )

        public_url = f"{MINIO_PUBLIC_URL}/{object_key}"
        uploaded_urls.append(public_url)

    return {"urls": uploaded_urls}
