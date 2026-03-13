from __future__ import annotations

from pathlib import Path

from .sensitivity import detect_sensitive_content, mask_sensitive_content


def classify_file(file_name: str) -> dict:
    suffix = Path(file_name).suffix.lower().lstrip(".")
    mapping = {
        "pdf": "report",
        "csv": "data_extract",
        "xlsx": "spreadsheet",
        "docx": "policy_document",
        "txt": "note",
    }
    return {"file_type": suffix or "unknown", "document_type": mapping.get(suffix, "other")}


def chunk_text(text: str, chunk_size: int = 220) -> list[dict]:
    chunks = []
    cleaned = " ".join(text.split())
    for index in range(0, len(cleaned), chunk_size):
        part = cleaned[index:index + chunk_size]
        chunks.append({"ordinal": len(chunks) + 1, "text": part, "page_anchor": f"chunk-{len(chunks)+1}"})
    return chunks


def ingest_text(file_name: str, text: str, reporting_period: str, business_unit: str) -> dict:
    file_info = classify_file(file_name)
    sensitivity = detect_sensitive_content(text)
    stored_text = text if sensitivity["indexing_allowed"] else mask_sensitive_content(text)
    chunks = chunk_text(stored_text)
    return {
        "file_name": file_name,
        "file_type": file_info["file_type"],
        "document_type": file_info["document_type"],
        "reporting_period": reporting_period,
        "business_unit": business_unit,
        "sensitivity": sensitivity,
        "chunks": chunks,
    }
