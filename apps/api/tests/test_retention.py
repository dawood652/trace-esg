import unittest
from datetime import date

from app.services.retention import deletion_decision


class RetentionTests(unittest.TestCase):
    def test_export_gate_for_deletion(self):
        decision = deletion_decision(date(2018, 1, 1), date(2026, 3, 12), 365, True, False)
        self.assertFalse(decision["eligible_for_hard_delete"])
        self.assertTrue(decision["requires_export"])

    def test_hard_delete_ready(self):
        decision = deletion_decision(date(2018, 1, 1), date(2026, 3, 12), 365, True, True)
        self.assertTrue(decision["eligible_for_hard_delete"])


if __name__ == "__main__":
    unittest.main()
