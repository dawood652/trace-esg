from __future__ import annotations

from typing import Optional

try:
    from fastapi import FastAPI, File, Form, HTTPException, UploadFile
    from fastapi.middleware.cors import CORSMiddleware
except ImportError as exc:  # pragma: no cover
    raise RuntimeError(
        "FastAPI dependencies are not installed. Install apps/api/requirements.txt or run via Docker."
    ) from exc

from pydantic import BaseModel

from .repositories.state_store import (
    calculate_kpi,
    create_disclosure_draft,
    create_questionnaire_answer,
    get_dashboard,
    get_security_settings,
    get_tenant,
    list_module,
    reset_state,
    review_approval,
    upload_evidence,
    submit_metric,
)
from .routers import build_router_payload


app = FastAPI(
    title="ESG Junior Analyst Agent API",
    version="0.2.0",
    description="Secure Europe-first ESG operations API with approval-gated AI workflows.",
)


class MetricSubmissionPayload(BaseModel):
    metric_id: str
    value: float
    unit: str
    reporting_period: str
    owner: str
    evidence_file_id: Optional[str] = None
    completeness: float = 1.0
    evidence_count: int = 1
    anomaly_flag: bool = False


class KpiCalculationPayload(BaseModel):
    metric_id: str
    reporting_period: str


class DisclosureDraftPayload(BaseModel):
    requirement_code: str


class QuestionnaireDraftPayload(BaseModel):
    questionnaire_id: str
    question: str


class ApprovalReviewPayload(BaseModel):
    reviewer: str
    decision: str
    comment: str = ""

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/health")
def health() -> dict:
    return {"status": "ok", "service": "esg-junior-analyst-agent-api"}


@app.get("/api/demo")
def demo() -> dict:
    return build_router_payload()


@app.get("/api/dashboard")
def dashboard() -> dict:
    return build_router_payload()["dashboard"]


@app.get("/api/tenants")
def tenants() -> dict:
    payload = build_router_payload()
    return {"items": [payload["dashboard"]["tenant"]]}


@app.get("/api/tenants/{tenant_id}/dashboard")
def tenant_dashboard(tenant_id: str) -> dict:
    tenant = get_tenant(tenant_id)
    if tenant is None:
        raise HTTPException(status_code=404, detail="Tenant not found")
    return get_dashboard(tenant_id)


@app.get("/api/regulations")
def regulations() -> dict:
    return {"items": build_router_payload()["regulations"]}


@app.get("/api/reporting-periods")
def reporting_periods() -> dict:
    return {"items": build_router_payload()["reporting_periods"]}


@app.get("/api/data-requests")
def data_requests() -> dict:
    return {"items": build_router_payload()["data_requests"]}


@app.get("/api/metric-registry")
def metric_registry() -> dict:
    return {"items": build_router_payload()["metric_registry"]}


@app.post("/api/tenants/{tenant_id}/evidence/upload")
async def evidence_upload(
    tenant_id: str,
    file: UploadFile = File(...),
    reporting_period: str = Form(...),
    business_unit: str = Form(...),
    topic: str = Form(...),
) -> dict:
    tenant = get_tenant(tenant_id)
    if tenant is None:
        raise HTTPException(status_code=404, detail="Tenant not found")
    content = await file.read()
    return upload_evidence(tenant_id, file.filename, content, reporting_period, business_unit, topic)


@app.get("/api/emissions")
def emissions() -> dict:
    return build_router_payload()["emissions"]


@app.get("/api/materiality")
def materiality() -> dict:
    return build_router_payload()["materiality"]


@app.get("/api/disclosures")
def disclosures() -> dict:
    return build_router_payload()["disclosures"]


@app.get("/api/evidence")
def evidence() -> dict:
    return build_router_payload()["evidence"]


@app.get("/api/tenants/{tenant_id}/evidence")
def tenant_evidence(tenant_id: str) -> dict:
    return {
        "files": list_module(tenant_id, "evidence_files"),
        "chunks": list_module(tenant_id, "evidence_chunks"),
    }


@app.post("/api/tenants/{tenant_id}/metric-submissions")
def metric_submissions(tenant_id: str, payload: MetricSubmissionPayload) -> dict:
    try:
        return submit_metric(tenant_id, payload.model_dump())
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/api/tenants/{tenant_id}/kpis/calculate")
def kpis_calculate(tenant_id: str, payload: KpiCalculationPayload) -> dict:
    try:
        return calculate_kpi(tenant_id, payload.metric_id, payload.reporting_period)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.get("/api/questionnaires")
def questionnaires() -> dict:
    return build_router_payload()["questionnaires"]


@app.get("/api/tenants/{tenant_id}/disclosures")
def tenant_disclosures(tenant_id: str) -> dict:
    state = build_router_payload()
    return {
        "requirements": list_module(tenant_id, "disclosure_requirements"),
        "drafts": list_module(tenant_id, "disclosure_drafts"),
        "approvals": [
            item
            for item in list_module(tenant_id, "approvals")
            if item.get("tenant_id", tenant_id) == tenant_id and item["target_type"] == "disclosure_draft"
        ],
        "seed_example": state["disclosures"]["draft_example"],
    }


@app.get("/api/tenants/{tenant_id}/questionnaires")
def tenant_questionnaires(tenant_id: str) -> dict:
    return {
        "questionnaires": list_module(tenant_id, "questionnaires"),
        "answers": list_module(tenant_id, "questionnaire_answers"),
        "approvals": [
            item
            for item in list_module(tenant_id, "approvals")
            if item.get("tenant_id", tenant_id) == tenant_id and item["target_type"] == "questionnaire_answer"
        ],
    }


@app.post("/api/tenants/{tenant_id}/disclosures/draft")
def disclosures_draft(tenant_id: str, payload: DisclosureDraftPayload) -> dict:
    try:
        return create_disclosure_draft(tenant_id, payload.requirement_code)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/api/tenants/{tenant_id}/questionnaires/draft-answer")
def questionnaire_draft(tenant_id: str, payload: QuestionnaireDraftPayload) -> dict:
    try:
        return create_questionnaire_answer(tenant_id, payload.questionnaire_id, payload.question)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.get("/api/workflows")
def workflows() -> dict:
    payload = build_router_payload()
    return {
        "tasks": payload["tasks"],
        "approvals": payload["approvals"],
    }


@app.post("/api/tenants/{tenant_id}/approvals/{approval_id}/review")
def approvals_review(tenant_id: str, approval_id: str, payload: ApprovalReviewPayload) -> dict:
    try:
        return review_approval(tenant_id, approval_id, payload.reviewer, payload.decision, payload.comment)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.get("/api/audit-logs")
def audit_logs() -> dict:
    return {"items": build_router_payload()["audit_logs"]}


@app.get("/api/tenants/{tenant_id}/audit-logs")
def tenant_audit_logs(tenant_id: str) -> dict:
    return {"items": [item for item in list_module(tenant_id, "audit_logs") if item.get("tenant_id", tenant_id) == tenant_id or "tenant_id" not in item]}


@app.get("/api/security-settings")
def security_settings() -> dict:
    return build_router_payload()["security_settings"]


@app.get("/api/tenants/{tenant_id}/security-settings")
def tenant_security_settings(tenant_id: str) -> dict:
    return get_security_settings(tenant_id)


@app.post("/api/dev/reset")
def dev_reset() -> dict:
    state = reset_state()
    return {"status": "reset", "tenant_id": state["tenants"][0]["id"]}
