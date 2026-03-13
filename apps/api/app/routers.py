from __future__ import annotations

from typing import Any

from .repositories.state_store import get_dashboard, get_security_settings, list_module, load_state
from .services.disclosures import draft_disclosure
from .services.ingestion import ingest_text
from .services.questionnaire import draft_questionnaire_answer


def build_router_payload() -> dict[str, Any]:
    demo = load_state()
    disclosure = draft_disclosure(
        "ESRS E1-1 Climate transition plan",
        demo["evidence_chunks"][:2],
        demo["metric_values"][:1],
    )
    questionnaire_answer = draft_questionnaire_answer(
        "Describe how the company tracks energy and emissions data.",
        demo["evidence_chunks"],
    )
    ingestion_preview = ingest_text(
        "workforce_extract.txt",
        "Payroll owner: clara@example.com salary review for 12.12.12-123.45 and training completion notes.",
        "FY2025",
        "Corporate HR",
    )
    return {
        "dashboard": get_dashboard("tenant-belgium-001"),
        "regulations": list_module("tenant-belgium-001", "regulations"),
        "reporting_periods": list_module("tenant-belgium-001", "reporting_periods"),
        "data_requests": list_module("tenant-belgium-001", "data_requests"),
        "metric_registry": list_module("tenant-belgium-001", "metric_definitions"),
        "emissions": demo["emissions"],
        "materiality": demo["materiality_workspace"],
        "disclosures": {
            "requirements": demo["disclosure_requirements"],
            "draft_example": disclosure,
        },
        "evidence": {
            "files": demo["evidence_files"],
            "chunks": demo["evidence_chunks"],
            "ingestion_preview": ingestion_preview,
        },
        "questionnaires": {
            "questionnaires": demo["questionnaires"],
            "draft_example": questionnaire_answer,
        },
        "tasks": demo["tasks"],
        "approvals": demo["approvals"],
        "audit_logs": demo["audit_logs"],
        "security_settings": get_security_settings("tenant-belgium-001"),
    }
