from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ActivityRecord:
    scope: str
    category: str
    amount: float
    unit: str
    factor_value: float
    factor_unit: str
    source_name: str
    uncertainty_note: str


def calculate_emissions(records: list[ActivityRecord]) -> dict[str, float]:
    totals = {"scope_1": 0.0, "scope_2": 0.0, "scope_3": 0.0}
    for item in records:
        emissions = item.amount * item.factor_value
        key = item.scope.lower().replace(" ", "_")
        totals[key] = round(totals.get(key, 0.0) + emissions, 4)
    totals["total"] = round(sum(value for key, value in totals.items() if key.startswith("scope_")), 4)
    return totals


def recalculate_reporting_period(period: str, records: list[ActivityRecord]) -> dict:
    totals = calculate_emissions(records)
    return {
        "reporting_period": period,
        "totals": totals,
        "factor_sources": sorted({item.source_name for item in records}),
        "uncertainty_notes": [item.uncertainty_note for item in records if item.uncertainty_note],
    }
