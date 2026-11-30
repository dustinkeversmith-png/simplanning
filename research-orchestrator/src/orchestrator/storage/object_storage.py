"""Content-addressed SHA-256 object storage (Local filesystem + Cloudflare R2 S3)."""

from __future__ import annotations

import hashlib
from abc import ABC, abstractmethod
from pathlib import Path

import boto3

from orchestrator.config import OrchestratorSettings


class ObjectStore(ABC):
    backend_name: str

    @abstractmethod
    def put_bytes(self, data: bytes, key_prefix: str = "artifacts", content_type: str = "application/json") -> tuple[str, str, int]:
        """Store bytes deduplicated by SHA-256. Returns (sha256, object_key, size_bytes)."""

    @abstractmethod
    def get_bytes(self, object_key: str) -> bytes:
        """Retrieve raw bytes by object key."""


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


class LocalObjectStore(ObjectStore):
    backend_name = "local"

    def __init__(self, root_dir: Path) -> None:
        self.root_dir = Path(root_dir)
        self.root_dir.mkdir(parents=True, exist_ok=True)

    def put_bytes(self, data: bytes, key_prefix: str = "artifacts", content_type: str = "application/json") -> tuple[str, str, int]:
        digest = _sha256(data)
        ext = "json" if "json" in content_type else "bin"
        object_key = f"{key_prefix}/{digest[:2]}/{digest}.{ext}"
        dest = self.root_dir / object_key
        dest.parent.mkdir(parents=True, exist_ok=True)
        if not dest.exists():
            dest.write_bytes(data)
        return digest, object_key, len(data)

    def get_bytes(self, object_key: str) -> bytes:
        return (self.root_dir / object_key).read_bytes()


class CloudflareR2ObjectStore(ObjectStore):
    backend_name = "r2"

    def __init__(self, account_id: str, access_key_id: str, secret_access_key: str, bucket_name: str) -> None:
        self.bucket_name = bucket_name
        self.client = boto3.client(
            "s3",
            endpoint_url=f"https://{account_id}.r2.cloudflarestorage.com",
            aws_access_key_id=access_key_id,
            aws_secret_access_key=secret_access_key,
            region_name="auto",
        )

    def put_bytes(self, data: bytes, key_prefix: str = "artifacts", content_type: str = "application/json") -> tuple[str, str, int]:
        digest = _sha256(data)
        ext = "json" if "json" in content_type else "bin"
        object_key = f"{key_prefix}/{digest[:2]}/{digest}.{ext}"
        self.client.put_object(
            Bucket=self.bucket_name,
            Key=object_key,
            Body=data,
            ContentType=content_type,
        )
        return digest, object_key, len(data)

    def get_bytes(self, object_key: str) -> bytes:
        resp = self.client.get_object(Bucket=self.bucket_name, Key=object_key)
        return resp["Body"].read()


def build_object_store(settings: OrchestratorSettings) -> ObjectStore:
    if settings.object_store_backend == "r2" and settings.r2_account_id and settings.r2_access_key_id:
        return CloudflareR2ObjectStore(
            account_id=settings.r2_account_id,
            access_key_id=settings.r2_access_key_id,
            secret_access_key=settings.r2_secret_access_key,
            bucket_name=settings.r2_bucket_name,
        )
    return LocalObjectStore(settings.resolved_object_store_dir)
