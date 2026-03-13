import unittest

from app.services.metrics import (
    MetricSubmissionRecord,
    build_lineage,
    data_quality_score,
    emissions_intensity,
    energy_use_total_kwh,
    governance_completion_ratio,
    incident_rate,
    training_hours_per_employee,
    workforce_diversity_ratio,
)


class MetricsTests(unittest.TestCase):
    def test_energy_total(self):
        self.assertEqual(energy_use_total_kwh([(1000, "kwh"), (2, "mwh")]), 3000.0)

    def test_other_kpis(self):
        self.assertEqual(emissions_intensity(240.0, 120.0), 2.0)
        self.assertEqual(workforce_diversity_ratio(48, 120), 0.4)
        self.assertEqual(training_hours_per_employee(960.0, 120), 8.0)
        self.assertEqual(incident_rate(3, 400000), 1.5)
        self.assertEqual(governance_completion_ratio(18, 20), 0.9)

    def test_quality_and_lineage(self):
        submissions = [
            MetricSubmissionRecord("m1", 10, "kwh", 0.9, 2),
            MetricSubmissionRecord("m2", 20, "kwh", 0.8, 1, anomaly_flag=True),
        ]
        self.assertEqual(data_quality_score(submissions), 0.83)
        lineage = build_lineage(submissions, "energy_use_total")
        self.assertEqual(lineage["source_count"], 2)


if __name__ == "__main__":
    unittest.main()
