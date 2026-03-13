import unittest

from app.services.permissions import ResourceContext, UserContext, has_access


class PermissionTests(unittest.TestCase):
    def test_tenant_isolation(self):
        user = UserContext(tenant_id="tenant-a", role="admin")
        resource = ResourceContext(
            tenant_id="tenant-b",
            entity="plant-1",
            topic="climate",
            document_class="internal",
            action="read",
        )
        self.assertFalse(has_access(user, resource))

    def test_scoped_access(self):
        user = UserContext(
            tenant_id="tenant-a",
            role="reviewer",
            business_entities=("brussels-hq",),
            topics=("climate",),
            document_classes=("internal", "confidential"),
            approval_authority=True,
        )
        resource = ResourceContext(
            tenant_id="tenant-a",
            entity="brussels-hq",
            topic="climate",
            document_class="confidential",
            action="approve",
            requires_approval_authority=True,
        )
        self.assertTrue(has_access(user, resource))


if __name__ == "__main__":
    unittest.main()
