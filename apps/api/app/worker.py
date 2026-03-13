from __future__ import annotations

try:
    from celery import Celery
except ImportError as exc:  # pragma: no cover
    raise RuntimeError(
        "Celery is not installed. Install apps/api/requirements.txt or run via Docker."
    ) from exc

from .config import settings


celery_app = Celery("esg_junior_analyst_agent", broker=settings.redis_url, backend=settings.redis_url)


@celery_app.task(name="jobs.reindex_evidence")
def reindex_evidence(tenant_id: str) -> dict:
    return {"tenant_id": tenant_id, "status": "queued_for_reindex"}
