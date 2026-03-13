import unittest

from app.services.questionnaire import draft_questionnaire_answer


class QuestionnaireTests(unittest.TestCase):
    def test_grounding_requires_approved_evidence(self):
        draft = draft_questionnaire_answer("How do you monitor energy use?", [])
        self.assertEqual(draft["confidence"], 0.1)
        self.assertIn("No approved evidence found.", draft["warnings"])

    def test_grounded_answer(self):
        draft = draft_questionnaire_answer(
            "How do you monitor energy use?",
            [{"id": "chunk-1", "source": "Energy SOP", "page_anchor": "p.2", "approval_state": "approved"}],
        )
        self.assertEqual(len(draft["citations"]), 1)
        self.assertEqual(draft["approval_state"], "pending_human_review")


if __name__ == "__main__":
    unittest.main()
