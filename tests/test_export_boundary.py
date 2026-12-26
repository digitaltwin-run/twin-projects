"""Tests for TP-01 public/private package export boundary."""

import pytest

from twin_projects.export_boundary import build_package_export


def test_public_export_strips_cost_and_margin_fields():
    pub = build_package_export(
        source="fixture:pkg",
        version="1.0.0",
        visibility="public",
        tenant_scope=None,
        payload={
            "name": "bracket",
            "cost_minor": 999,
            "nested": {"margin": 0.3, "ok": True},
        },
    )
    assert pub["cost_data_present"] is False
    assert pub["payload"] == {"name": "bracket", "nested": {"ok": True}}


def test_private_package_requires_dedicated_tenant_scope():
    with pytest.raises(ValueError, match="tenant_scope"):
        build_package_export(
            source="fixture:pkg",
            version="1.0.0",
            visibility="private",
            tenant_scope="",
            payload={},
        )
    priv = build_package_export(
        source="fixture:pkg",
        version="1.0.0",
        visibility="private",
        tenant_scope="tenant-alpha",
        payload={"cost_minor": 999},
    )
    assert priv["tenant_scope"] == "tenant-alpha"
    assert priv["payload"]["cost_minor"] == 999
