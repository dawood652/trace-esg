from __future__ import annotations


def map_requirement_support(requirement_code: str, evidence_chunks: list[dict], metric_values: list[dict]) -> dict:
    matching_evidence = [chunk for chunk in evidence_chunks if requirement_code in chunk.get("mapped_requirements", [])]
    matching_metrics = [metric for metric in metric_values if requirement_code in metric.get("mapped_requirements", [])]
    support_count = len(matching_evidence) + len(matching_metrics)
    if support_count >= 2:
        status = "fully_supported"
    elif support_count == 1:
        status = "partially_supported"
    else:
        status = "unsupported"
    return {
        "requirement_code": requirement_code,
        "status": status,
        "evidence_ids": [chunk["id"] for chunk in matching_evidence],
        "metric_ids": [metric["id"] for metric in matching_metrics],
    }


def draft_disclosure(requirement_title: str, evidence_chunks: list[dict], metric_values: list[dict]) -> dict:
    if not evidence_chunks and not metric_values:
        return {
            "text": "Insufficient approved evidence is available to draft this disclosure.",
            "citations": [],
            "confidence": 0.22,
            "assumptions": ["No approved evidence or KPI records were available."],
            "approval_state": "pending_human_review",
        }
    citations = [
        {
            "type": "evidence_chunk",
            "id": chunk["id"],
            "source": chunk["source"],
            "page_anchor": chunk["page_anchor"],
        }
        for chunk in evidence_chunks
    ]
    citations.extend(
        {
            "type": "metric_value",
            "id": metric["id"],
            "source": metric["name"],
            "page_anchor": metric.get("reporting_period", "current"),
        }
        for metric in metric_values
    )
    text = (
        f"{requirement_title}: based on approved company evidence, the organization maintains documented processes "
        f"and supporting KPI records for this topic. Analyst review is required before this narrative is used externally."
    )
    confidence = round(min(0.91, 0.45 + 0.12 * len(citations)), 2)
    assumptions = ["Narrative drafted only from approved evidence and structured records."]
    return {
        "text": text,
        "citations": citations,
        "confidence": confidence,
        "assumptions": assumptions,
        "approval_state": "pending_human_review",
    }
