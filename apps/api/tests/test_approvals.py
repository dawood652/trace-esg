import unittest

from app.services.approvals import transition_approval


class ApprovalTests(unittest.TestCase):
    def test_approval_transitions(self):
        self.assertEqual(transition_approval("pending_human_review", "approve"), "approved")
        self.assertEqual(transition_approval("approved", "reset"), "pending_human_review")
        self.assertEqual(transition_approval("pending_human_review", "reject"), "rejected")


if __name__ == "__main__":
    unittest.main()
