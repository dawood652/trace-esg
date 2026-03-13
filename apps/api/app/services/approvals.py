from __future__ import annotations


VALID_STATES = {"pending_human_review", "approved", "rejected"}


def transition_approval(current_state: str, action: str) -> str:
    if current_state not in VALID_STATES:
        raise ValueError("Unknown approval state")
    if action == "approve":
        return "approved"
    if action == "reject":
        return "rejected"
    if action == "reset":
        return "pending_human_review"
    raise ValueError("Unknown action")
