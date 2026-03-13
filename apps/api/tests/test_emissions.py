import unittest

from app.services.emissions import ActivityRecord, calculate_emissions, recalculate_reporting_period


class EmissionsTests(unittest.TestCase):
    def test_emissions_rollup(self):
        records = [
            ActivityRecord("Scope 1", "natural_gas", 100, "mwh", 0.2, "tco2e/mwh", "DEFRA", ""),
            ActivityRecord("Scope 2", "electricity", 80, "mwh", 0.12, "tco2e/mwh", "Residual mix", "location-based"),
            ActivityRecord("Scope 3", "business_travel", 30, "km", 0.01, "tco2e/km", "Consultancy factor", ""),
        ]
        totals = calculate_emissions(records)
        self.assertEqual(totals["scope_1"], 20.0)
        self.assertEqual(totals["total"], 29.9)
        report = recalculate_reporting_period("FY2025", records)
        self.assertEqual(report["reporting_period"], "FY2025")
        self.assertIn("DEFRA", report["factor_sources"])


if __name__ == "__main__":
    unittest.main()
