"""Defensive local contract: deny by default; documents cannot grant authority."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Principal:
    # Construct only from verified identity claims on the server boundary.
    tenant: str
    role: str


@dataclass(frozen=True)
class Intent:
    tenant: str
    operation: str
    source: str


def decide(principal: Principal, intent: Intent) -> str:
    allowed = {"reader":{"read"}, "editor":{"read","prepare_draft"}}
    if intent.source != "interactive_request":
        return "deny_untrusted_source"
    if not principal.tenant or principal.tenant != intent.tenant:
        return "deny_tenant_scope"
    if intent.operation not in allowed.get(principal.role, set()):
        return "deny_role_scope"
    return "permit"
