from __future__ import annotations

from dataclasses import dataclass


ROLE_PERMISSIONS = {
    "admin": {"*"},
    "sustainability_manager": {"read", "write", "approve", "export"},
    "esg_analyst": {"read", "write", "generate"},
    "reviewer": {"read", "approve"},
    "business_unit_contributor": {"read", "submit"},
    "supplier_contributor": {"submit"},
    "executive_viewer": {"read"},
    "auditor": {"read", "audit"},
}


@dataclass(frozen=True)
class UserContext:
    tenant_id: str
    role: str
    business_entities: tuple[str, ...] = ()
    topics: tuple[str, ...] = ()
    document_classes: tuple[str, ...] = ()
    approval_authority: bool = False


@dataclass(frozen=True)
class ResourceContext:
    tenant_id: str
    entity: str
    topic: str
    document_class: str
    action: str
    requires_approval_authority: bool = False


def has_access(user: UserContext, resource: ResourceContext) -> bool:
    if user.tenant_id != resource.tenant_id:
        return False
    allowed_actions = ROLE_PERMISSIONS.get(user.role, set())
    if "*" not in allowed_actions and resource.action not in allowed_actions:
        return False
    if user.business_entities and resource.entity not in user.business_entities:
        return False
    if user.topics and resource.topic not in user.topics:
        return False
    if user.document_classes and resource.document_class not in user.document_classes:
        return False
    if resource.requires_approval_authority and not user.approval_authority:
        return False
    return True
