import pytest

from odre import datasets


def test_successful_download_writes_file(monkeypatch, tmp_path):
    monkeypatch.setattr(datasets, "fetch_bytes", lambda url: b"[1, 2, 3]")

    path = datasets.download_dataset("some-dataset", out_dir=tmp_path)

    assert path.read_bytes() == b"[1, 2, 3]"
    assert list(tmp_path.glob("*.tmp")) == []


def test_failed_download_leaves_no_partial_file(monkeypatch, tmp_path):
    def boom(url):
        raise RuntimeError("network down")

    monkeypatch.setattr(datasets, "fetch_bytes", boom)

    with pytest.raises(RuntimeError):
        datasets.download_dataset("some-dataset", out_dir=tmp_path)

    assert list(tmp_path.iterdir()) == []
