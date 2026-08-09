"""Regression tests for server-side-only Prospeo credentials."""

import pytest

from deal_bot import prospect_mapper
from enrichment import prospeo_client


def test_prospeo_client_requires_environment_key(monkeypatch):
    monkeypatch.delenv("PROSPEO_API_KEY", raising=False)

    with pytest.raises(ValueError, match="PROSPEO_API_KEY is not configured"):
        prospeo_client._get_api_key()


def test_prospeo_client_reads_environment_key(monkeypatch):
    monkeypatch.setenv("PROSPEO_API_KEY", "test-key")

    assert prospeo_client._get_api_key() == "test-key"


def test_prospect_mapper_skips_network_without_key(monkeypatch):
    monkeypatch.setattr(prospect_mapper, "PROSPEO_API_KEY", "")

    def fail_if_called(*_args, **_kwargs):
        raise AssertionError("Prospeo must not be called without a configured key")

    monkeypatch.setattr(prospect_mapper.SESSION, "post", fail_if_called)

    assert prospect_mapper.find_email_prospeo("Ada", "Lovelace", "example.com") == ("", 0.0)
