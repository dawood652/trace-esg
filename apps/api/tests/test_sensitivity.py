import unittest

from app.services.ingestion import ingest_text
from app.services.sensitivity import detect_sensitive_content, mask_sensitive_content


class SensitivityTests(unittest.TestCase):
    def test_detection_and_masking(self):
        text = "Payroll review for clara@example.com and 12.12.12-123.45"
        result = detect_sensitive_content(text)
        self.assertTrue(result["sensitive"])
        self.assertEqual(result["suggested_classification"], "restricted")
        self.assertIn("[redacted-email]", mask_sensitive_content(text))

    def test_ingestion_restricts_indexing(self):
        result = ingest_text("hr_extract.txt", "salary and payroll for clara@example.com", "FY2025", "HR")
        self.assertFalse(result["sensitivity"]["indexing_allowed"])
        self.assertTrue(result["chunks"])


if __name__ == "__main__":
    unittest.main()
