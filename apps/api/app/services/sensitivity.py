from __future__ import annotations

import re


PATTERNS = {
    "email": re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
    "iban": re.compile(r"\b[A-Z]{2}\d{2}[A-Z0-9]{10,30}\b"),
    "national_id_like": re.compile(r"\b\d{2}\.\d{2}\.\d{2}-\d{3}\.\d{2}\b"),
    "salary": re.compile(r"\b(?:salary|payroll|gross pay|bonus)\b", re.IGNORECASE),
}


def detect_sensitive_content(text: str) -> dict:
    matches = {name: bool(pattern.search(text)) for name, pattern in PATTERNS.items()}
    sensitive = any(matches.values())
    suggested_classification = "restricted" if matches["salary"] or matches["national_id_like"] else "confidential" if sensitive else "internal"
    indexing_allowed = not sensitive or suggested_classification == "internal"
    return {
        "sensitive": sensitive,
        "matches": matches,
        "suggested_classification": suggested_classification,
        "indexing_allowed": indexing_allowed,
    }


def mask_sensitive_content(text: str) -> str:
    masked = text
    masked = PATTERNS["email"].sub("[redacted-email]", masked)
    masked = PATTERNS["iban"].sub("[redacted-iban]", masked)
    masked = PATTERNS["national_id_like"].sub("[redacted-national-id]", masked)
    return masked
