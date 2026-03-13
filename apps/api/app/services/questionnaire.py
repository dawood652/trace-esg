from __future__ import annotations


def draft_questionnaire_answer(question: str, approved_evidence: list[dict]) -> dict:
    usable = [chunk for chunk in approved_evidence if chunk.get("approval_state") == "approved"]
    if not usable:
        return {
            "answer": "Missing approved evidence. Human follow-up is required before this questionnaire item can be completed.",
            "citations": [],
            "confidence": 0.1,
            "warnings": ["No approved evidence found."],
            "approval_state": "pending_human_review",
        }
    citations = [
        {
            "chunk_id": chunk["id"],
            "source": chunk["source"],
            "page_anchor": chunk["page_anchor"],
        }
        for chunk in usable[:3]
    ]
    answer = f"{question} Approved internal evidence indicates documented practices on this topic, subject to reviewer confirmation before export."
    confidence = round(min(0.88, 0.4 + 0.15 * len(citations)), 2)
    warnings = []
    if len(usable) == 1:
        warnings.append("Only one approved evidence source was available.")
    return {
        "answer": answer,
        "citations": citations,
        "confidence": confidence,
        "warnings": warnings,
        "approval_state": "pending_human_review",
    }
