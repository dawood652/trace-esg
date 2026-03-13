from dataclasses import dataclass
import os


@dataclass(frozen=True)
class Settings:
    database_url: str = os.getenv("DATABASE_URL", "sqlite:///./esg_ops.db")
    redis_url: str = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    secret_key: str = os.getenv("SECRET_KEY", "local-dev-secret")
    model_access_mode: str = os.getenv("MODEL_ACCESS_MODE", "approved_evidence_only")
    default_retention_days: int = int(os.getenv("DEFAULT_RETENTION_DAYS", "2555"))
    max_upload_mb: int = int(os.getenv("MAX_UPLOAD_MB", "25"))
    allowed_file_types: tuple[str, ...] = tuple(
        value.strip() for value in os.getenv("ALLOWED_FILE_TYPES", "pdf,csv,xlsx,docx,txt").split(",")
    )


settings = Settings()
