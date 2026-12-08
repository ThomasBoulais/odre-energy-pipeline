import importlib

from odre import config


def test_data_dir_defaults_to_project_data(monkeypatch):
    monkeypatch.delenv("ODRE_DATA_DIR", raising=False)
    reloaded = importlib.reload(config)

    assert reloaded.DATA_DIR == reloaded.PROJECT_ROOT / "data"


def test_data_dir_respects_environment_override(monkeypatch, tmp_path):
    monkeypatch.setenv("ODRE_DATA_DIR", str(tmp_path))
    reloaded = importlib.reload(config)

    assert reloaded.DATA_DIR == tmp_path
