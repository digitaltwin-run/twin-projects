"""Public cost-free export and private tenant-scoped package boundary (TP-01)."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

EXPORT_SCHEMA = "digitaltwin.twin-projects.export/v1"
COST_KEYS: frozenset[str] = frozenset(
    {
        "cost",
        "costs",
        "cost_minor",
        "unit_cost",
        "margin",
        "marza",
        "koszt",
        "contractor_cost",
        "markup",
    }
)


def _strip_cost_fields(node: Any) -> Any:
    if isinstance(node, dict):
        return {
            k: _strip_cost_fields(v)
            for k, v in node.items()
            if str(k).lower() not in COST_KEYS
        }
    if isinstance(node, list):
        return [_strip_cost_fields(x) for x in node]
    return node


def build_package_export(
    *,
    source: str,
    version: str,
    visibility: str,
    tenant_scope: str | None,
    payload: Mapping[str, Any],
) -> dict[str, Any]:
    """Emit a public cost-free export or a strictly tenant-scoped private package."""
    if not source.strip() or not version.strip():
        raise ValueError("source and version must be non-empty")
    if visibility == "public":
        return {
            "schema": EXPORT_SCHEMA,
            "source": source.strip(),
            "version": version.strip(),
            "visibility": "public",
            "tenant_scope": None,
            "payload": _strip_cost_fields(dict(payload)),
            "cost_data_present": False,
            "status": "PUBLIC_EXPORT_READY",
            "deployment_verified": False,
        }
    if visibility == "private":
        if not isinstance(tenant_scope, str) or not tenant_scope.strip():
            raise ValueError(
                "private package requires an explicit dedicated tenant_scope"
            )
        return {
            "schema": EXPORT_SCHEMA,
            "source": source.strip(),
            "version": version.strip(),
            "visibility": "private",
            "tenant_scope": tenant_scope.strip(),
            "payload": dict(payload),
            "status": "PRIVATE_SCOPED_READY",
            "deployment_verified": False,
        }
    raise ValueError(f"unsupported visibility: {visibility!r}")
