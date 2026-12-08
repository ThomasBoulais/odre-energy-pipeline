import pytest

from odre import datasets


def test_one_failure_does_not_abort_the_run(monkeypatch, tmp_path):
    def fake_fetch(url):
        if "bad" in url:
            raise RuntimeError("boom")
        return b"[]"

    monkeypatch.setattr(datasets, "fetch_bytes", fake_fetch)

    with pytest.raises(RuntimeError, match="bad-one"):
        datasets.download_datasets(
            ["prod-igr-prosp-reg-grtgaz", "igra-reg", "bad-one"], out_dir=tmp_path
        )

    assert len(list(tmp_path.iterdir())) == 2
