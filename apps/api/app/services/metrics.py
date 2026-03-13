from __future__ import annotations

from dataclasses import dataclass


UNIT_FACTORS = {
    ("kwh", "mwh"): 0.001,
    ("mwh", "kwh"): 1000.0,
    ("kg", "t"): 0.001,
    ("t", "kg"): 1000.0,
}


@dataclass(frozen=True)
class MetricSubmissionRecord:
    metric_id: str
    value: float
    unit: str
    completeness: float
    evidence_count: int
    anomaly_flag: bool = False


def convert_unit(value: float, from_unit: str, to_unit: str) -> float:
    if from_unit == to_unit:
        return value
    factor = UNIT_FACTORS[(from_unit.lower(), to_unit.lower())]
    return round(value * factor, 4)


def data_quality_score(submissions: list[MetricSubmissionRecord]) -> float:
    if not submissions:
        return 0.0
    total = 0.0
    for item in submissions:
        evidence_bonus = min(item.evidence_count * 0.05, 0.15)
        anomaly_penalty = 0.2 if item.anomaly_flag else 0.0
        total += max(0.0, min(1.0, item.completeness + evidence_bonus - anomaly_penalty))
    return round(total / len(submissions), 2)


def energy_use_total_kwh(values: list[tuple[float, str]]) -> float:
    return round(sum(convert_unit(value, unit, "kwh") for value, unit in values), 2)


def emissions_intensity(total_emissions_tco2e: float, production_units: float) -> float:
    if production_units <= 0:
        return 0.0
    return round(total_emissions_tco2e / production_units, 4)


def workforce_diversity_ratio(diverse_count: int, total_count: int) -> float:
    if total_count <= 0:
        return 0.0
    return round(diverse_count / total_count, 4)


def training_hours_per_employee(total_training_hours: float, employee_count: int) -> float:
    if employee_count <= 0:
        return 0.0
    return round(total_training_hours / employee_count, 2)


def incident_rate(recordable_incidents: int, total_hours_worked: float) -> float:
    if total_hours_worked <= 0:
        return 0.0
    return round((recordable_incidents * 200000) / total_hours_worked, 4)


def governance_completion_ratio(completed_controls: int, total_controls: int) -> float:
    if total_controls <= 0:
        return 0.0
    return round(completed_controls / total_controls, 4)


def build_lineage(submissions: list[MetricSubmissionRecord], calculation_name: str) -> dict:
    return {
        "calculation_name": calculation_name,
        "source_metrics": [item.metric_id for item in submissions],
        "source_count": len(submissions),
        "quality_score": data_quality_score(submissions),
    }
