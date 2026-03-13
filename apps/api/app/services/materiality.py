from __future__ import annotations


def materiality_score(severity: float, likelihood: float, financial_materiality: float) -> float:
    return round((severity * 0.45) + (likelihood * 0.2) + (financial_materiality * 0.35), 2)


def generate_matrix(topics: list[dict]) -> list[dict]:
    matrix = []
    for topic in topics:
        score = materiality_score(topic["severity"], topic["likelihood"], topic["financial_materiality"])
        matrix.append(
            {
                "topic": topic["topic"],
                "impact_axis": round((topic["severity"] + topic["likelihood"]) / 2, 2),
                "financial_axis": topic["financial_materiality"],
                "overall_score": score,
                "rationale": topic["rationale"],
            }
        )
    return sorted(matrix, key=lambda item: item["overall_score"], reverse=True)
