from __future__ import annotations

from datetime import date, timedelta


def retention_expiry(created_on: date, retention_days: int) -> date:
    return created_on + timedelta(days=retention_days)


def deletion_decision(created_on: date, today: date, retention_days: int, export_required: bool, export_completed: bool) -> dict:
    expiry = retention_expiry(created_on, retention_days)
    eligible = today >= expiry and (not export_required or export_completed)
    return {
        "expiry_date": expiry.isoformat(),
        "eligible_for_hard_delete": eligible,
        "requires_export": export_required and not export_completed,
        "recommended_state": "ready_for_hard_delete" if eligible else "retain_or_soft_delete",
    }
