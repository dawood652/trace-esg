from __future__ import annotations

import csv
import json
from datetime import datetime
from pathlib import Path
from typing import Any
from uuid import uuid4

from app.config import settings

from ..services.disclosures import draft_disclosure
from ..services.ingestion import chunk_text, classify_file, ingest_text
from ..services.metrics import (
    MetricSubmissionRecord,
    build_lineage,
    data_quality_score,
    energy_use_total_kwh,
    training_hours_per_employee,
)
from ..services.questionnaire import draft_questionnaire_answer


ROOT = Path(__file__).resolve().parents[4]
SEED_FILE = ROOT / "seed" / "demo_tenant.json"
STATE_DIR = ROOT / "tmp"
STATE_FILE = STATE_DIR / "local_state.json"
UPLOAD_DIR = ROOT / "uploads"


def _now() -> str:
    return datetime.utcnow().replace(microsecond=0).isoformat() + "Z"


def _read_seed() -> dict[str, Any]:
    with SEED_FILE.open("r", encoding="utf-8") as handle:
        seed = json.load(handle)
    return {
        "tenants": [seed["tenant"]],
        "companies": seed["companies"],
        "business_units": seed["business_units"],
        "users": seed["users"],
        "reporting_periods": seed["reporting_periods"],
        "regulations": seed["regulations"],
        "data_requests": seed["data_requests"],
        "metric_definitions": seed["metric_definitions"],
        "metric_values": seed["metric_values"],
        "metric_submissions": [],
        "emissions": seed["emissions"],
        "materiality_workspace": seed["materiality_workspace"],
        "evidence_files": seed["evidence_files"],
        "evidence_chunks": seed["evidence_chunks"],
        "disclosure_requirements": seed["disclosure_requirements"],
        "disclosure_drafts": [],
        "questionnaires": seed["questionnaires"],
        "questionnaire_answers": [],
        "tasks": seed["tasks"],
        "approvals": seed["approvals"],
        "audit_logs": seed["audit_logs"],
        "dashboard": seed["dashboard"],
        "security_settings": seed["security_settings"],
    }


def ensure_state() -> None:
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    if not STATE_FILE.exists():
        save_state(_read_seed())


def load_state() -> dict[str, Any]:
    ensure_state()
    with STATE_FILE.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def save_state(state: dict[str, Any]) -> None:
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    with STATE_FILE.open("w", encoding="utf-8") as handle:
        json.dump(state, handle, indent=2)


def reset_state() -> dict[str, Any]:
    state = _read_seed()
    save_state(state)
    return state


def add_audit_log(state: dict[str, Any], tenant_id: str, event_type: str, resource_type: str, resource_id: str, detail: dict | None = None) -> dict:
    log = {
        "id": f"log-{uuid4().hex[:8]}",
        "tenant_id": tenant_id,
        "event_type": event_type,
        "resource_type": resource_type,
        "resource_id": resource_id,
        "detail": detail or {},
        "created_at": _now(),
    }
    state["audit_logs"].insert(0, log)
    return log


def get_tenant(tenant_id: str) -> dict | None:
    state = load_state()
    return next((item for item in state["tenants"] if item["id"] == tenant_id), None)


def get_dashboard(tenant_id: str) -> dict[str, Any]:
    state = load_state()
    tenant = next(item for item in state["tenants"] if item["id"] == tenant_id)
    return {
        "tenant": tenant,
        "readiness": state["dashboard"]["readiness"],
        "kpi_trends": state["dashboard"]["kpi_trends"],
        "approval_bottlenecks": state["dashboard"]["approval_bottlenecks"],
        "timeline": state["dashboard"]["timeline"],
    }


def list_module(tenant_id: str, module_name: str) -> list[dict[str, Any]]:
    state = load_state()
    return state.get(module_name, [])


def get_security_settings(tenant_id: str) -> dict[str, Any]:
    state = load_state()
    return state["security_settings"]


def _decode_file(file_name: str, content: bytes) -> str:
    suffix = Path(file_name).suffix.lower()
    if suffix == ".csv":
        text = content.decode("utf-8", errors="ignore")
        rows = csv.DictReader(text.splitlines())
        rendered_rows = [", ".join(f"{key}={value}" for key, value in row.items()) for row in rows]
        return "\n".join(rendered_rows)
    return content.decode("utf-8", errors="ignore")


def upload_evidence(tenant_id: str, file_name: str, content: bytes, reporting_period: str, business_unit: str, topic: str) -> dict:
    state = load_state()
    text = _decode_file(file_name, content)
    parsed = ingest_text(file_name, text, reporting_period, business_unit)
    file_id = f"file-{uuid4().hex[:8]}"
    file_dir = UPLOAD_DIR / tenant_id
    file_dir.mkdir(parents=True, exist_ok=True)
    storage_path = file_dir / f"{file_id}-{Path(file_name).name}"
    storage_path.write_bytes(content)

    evidence_file = {
        "id": file_id,
        "tenant_id": tenant_id,
        "filename": file_name,
        "file_type": parsed["file_type"],
        "topic": topic,
        "sensitivity": parsed["sensitivity"]["suggested_classification"],
        "reporting_period": reporting_period,
        "status": "restricted_from_indexing" if not parsed["sensitivity"]["indexing_allowed"] else "pending_review",
        "business_unit": business_unit,
        "storage_path": str(storage_path.relative_to(ROOT)),
    }
    state["evidence_files"].insert(0, evidence_file)

    created_chunks = []
    for item in parsed["chunks"]:
        chunk = {
            "id": f"chunk-{uuid4().hex[:8]}",
            "tenant_id": tenant_id,
            "source": file_name,
            "page_anchor": item["page_anchor"],
            "approval_state": "pending_human_review",
            "mapped_requirements": [],
            "text": item["text"],
        }
        state["evidence_chunks"].insert(0, chunk)
        created_chunks.append(chunk)

    add_audit_log(
        state,
        tenant_id,
        "evidence_uploaded",
        "evidence_file",
        file_id,
        {
            "sensitivity": evidence_file["sensitivity"],
            "chunk_count": len(created_chunks),
        },
    )
    save_state(state)
    return {"file": evidence_file, "chunks": created_chunks, "classification": parsed["sensitivity"]}


def submit_metric(tenant_id: str, payload: dict[str, Any]) -> dict:
    state = load_state()
    submission = {
        "id": f"ms-{uuid4().hex[:8]}",
        "tenant_id": tenant_id,
        "metric_id": payload["metric_id"],
        "value": payload["value"],
        "unit": payload["unit"],
        "reporting_period": payload["reporting_period"],
        "owner": payload["owner"],
        "evidence_file_id": payload.get("evidence_file_id"),
        "completeness": payload.get("completeness", 1.0),
        "evidence_count": payload.get("evidence_count", 1),
        "anomaly_flag": payload.get("anomaly_flag", False),
        "submitted_at": _now(),
    }
    state["metric_submissions"].insert(0, submission)
    add_audit_log(state, tenant_id, "metric_submitted", "metric_submission", submission["id"], {"metric_id": submission["metric_id"]})
    save_state(state)
    return submission


def calculate_kpi(tenant_id: str, metric_id: str, reporting_period: str) -> dict:
    state = load_state()
    submissions = [
        item
        for item in state["metric_submissions"]
        if item["tenant_id"] == tenant_id and item["metric_id"] == metric_id and item["reporting_period"] == reporting_period
    ]
    if not submissions:
        raise ValueError("No submissions found for metric and reporting period.")

    records = [
        MetricSubmissionRecord(
            metric_id=item["metric_id"],
            value=float(item["value"]),
            unit=item["unit"],
            completeness=float(item["completeness"]),
            evidence_count=int(item["evidence_count"]),
            anomaly_flag=bool(item["anomaly_flag"]),
        )
        for item in submissions
    ]

    if metric_id == "metric-energy-total":
        value = energy_use_total_kwh([(record.value, record.unit) for record in records])
        unit = "kwh"
        label = "Total energy use"
    elif metric_id == "metric-training-hours":
        first = submissions[0]
        value = training_hours_per_employee(float(first["value"]), int(first.get("employee_count", 1)))
        unit = "hours_per_employee"
        label = "Training hours per employee"
    else:
        value = float(records[0].value)
        unit = records[0].unit
        label = metric_id

    metric_value = {
        "id": f"mv-{uuid4().hex[:8]}",
        "tenant_id": tenant_id,
        "name": label,
        "value": value,
        "unit": unit,
        "reporting_period": reporting_period,
        "mapped_requirements": ["ESRS-E1-1"] if metric_id == "metric-energy-total" else [],
        "lineage": build_lineage(records, metric_id),
        "quality_score": data_quality_score(records),
        "approval_state": "pending_human_review",
    }
    state["metric_values"].insert(0, metric_value)
    add_audit_log(state, tenant_id, "kpi_calculated", "metric_value", metric_value["id"], {"metric_id": metric_id, "value": value})

    state["dashboard"]["kpi_trends"].insert(
        0,
        {"label": label, "current": f"{value} {unit}", "change": "new"},
    )
    save_state(state)
    return metric_value


def create_disclosure_draft(tenant_id: str, requirement_code: str) -> dict:
    state = load_state()
    requirement = next((item for item in state["disclosure_requirements"] if item["code"] == requirement_code), None)
    if requirement is None:
        raise ValueError("Requirement not found.")
    evidence = [
        item for item in state["evidence_chunks"]
        if item.get("tenant_id", tenant_id) == tenant_id and item["approval_state"] == "approved"
    ][:3]
    metric_values = [item for item in state["metric_values"] if item.get("tenant_id", tenant_id) == tenant_id][:2]
    draft = draft_disclosure(requirement["title"], evidence, metric_values)
    draft_record = {
        "id": f"dd-{uuid4().hex[:8]}",
        "tenant_id": tenant_id,
        "requirement_code": requirement_code,
        **draft,
    }
    state["disclosure_drafts"].insert(0, draft_record)
    approval = {
        "id": f"ap-{uuid4().hex[:8]}",
        "tenant_id": tenant_id,
        "target_type": "disclosure_draft",
        "target_id": draft_record["id"],
        "state": "pending_human_review",
        "reviewer": "Unassigned reviewer",
    }
    state["approvals"].insert(0, approval)
    add_audit_log(state, tenant_id, "disclosure_draft_created", "disclosure_draft", draft_record["id"], {"requirement_code": requirement_code})
    save_state(state)
    return {"draft": draft_record, "approval": approval}


def create_questionnaire_answer(tenant_id: str, questionnaire_id: str, question: str) -> dict:
    state = load_state()
    evidence = [item for item in state["evidence_chunks"] if item.get("tenant_id", tenant_id) == tenant_id or "tenant_id" not in item]
    answer = draft_questionnaire_answer(question, evidence)
    record = {
        "id": f"qa-{uuid4().hex[:8]}",
        "tenant_id": tenant_id,
        "questionnaire_id": questionnaire_id,
        "question": question,
        **answer,
    }
    state["questionnaire_answers"].insert(0, record)
    approval = {
        "id": f"ap-{uuid4().hex[:8]}",
        "tenant_id": tenant_id,
        "target_type": "questionnaire_answer",
        "target_id": record["id"],
        "state": "pending_human_review",
        "reviewer": "Unassigned reviewer",
    }
    state["approvals"].insert(0, approval)
    add_audit_log(state, tenant_id, "questionnaire_answer_created", "questionnaire_answer", record["id"], {"questionnaire_id": questionnaire_id})
    save_state(state)
    return {"answer": record, "approval": approval}


def review_approval(tenant_id: str, approval_id: str, reviewer: str, decision: str, comment: str) -> dict:
    state = load_state()
    approval = next((item for item in state["approvals"] if item["id"] == approval_id and item.get("tenant_id") == tenant_id), None)
    if approval is None:
        raise ValueError("Approval not found.")
    if approval["state"] != "pending_human_review":
        raise ValueError("Approval has already been reviewed.")

    approval["state"] = "approved" if decision == "approve" else "rejected"
    approval["reviewer"] = reviewer
    approval["comment"] = comment
    approval["reviewed_at"] = _now()

    target_collection = "disclosure_drafts" if approval["target_type"] == "disclosure_draft" else "questionnaire_answers"
    target = next((item for item in state[target_collection] if item["id"] == approval["target_id"]), None)
    if target:
        target["approval_state"] = approval["state"]

    add_audit_log(state, tenant_id, "approval_reviewed", "approval", approval_id, {"decision": approval["state"], "reviewer": reviewer})
    save_state(state)
    return approval
