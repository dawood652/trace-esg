import unittest

from app.services.disclosures import draft_disclosure, map_requirement_support


class DisclosureTests(unittest.TestCase):
    def test_support_mapping(self):
        result = map_requirement_support(
            "ESRS-E1-1",
            [{"id": "chunk-1", "mapped_requirements": ["ESRS-E1-1"]}],
            [{"id": "metric-1", "mapped_requirements": ["ESRS-E1-1"]}],
        )
        self.assertEqual(result["status"], "fully_supported")

    def test_disclosure_draft(self):
        draft = draft_disclosure(
            "Climate transition plan",
            [{"id": "chunk-1", "source": "Policy", "page_anchor": "p.4"}],
            [{"id": "metric-1", "name": "Scope 2 emissions", "reporting_period": "FY2025"}],
        )
        self.assertEqual(draft["approval_state"], "pending_human_review")
        self.assertGreater(draft["confidence"], 0.5)


if __name__ == "__main__":
    unittest.main()
