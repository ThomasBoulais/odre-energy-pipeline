import pytest

from odre import client


@pytest.mark.network
def test_catalog_endpoint_returns_datasets():
    raw = client.fetch_bytes(
        "https://odre.opendatasoft.com/api/explore/v2.1/catalog/exports/json"
    )
    assert len(raw) > 0
