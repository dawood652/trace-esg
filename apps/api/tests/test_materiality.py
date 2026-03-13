import unittest

from app.services.materiality import generate_matrix


class MaterialityTests(unittest.TestCase):
    def test_matrix_sorting(self):
        matrix = generate_matrix(
            [
                {"topic": "Climate", "severity": 4.8, "likelihood": 4.2, "financial_materiality": 4.6, "rationale": "High"},
                {"topic": "Training", "severity": 3.2, "likelihood": 2.9, "financial_materiality": 2.4, "rationale": "Lower"},
            ]
        )
        self.assertEqual(matrix[0]["topic"], "Climate")
        self.assertGreater(matrix[0]["overall_score"], matrix[1]["overall_score"])


if __name__ == "__main__":
    unittest.main()
