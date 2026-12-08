import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = Path(os.getenv("ODRE_DATA_DIR", PROJECT_ROOT / "data"))

RAW_DIR = DATA_DIR / "raw"
CATALOG_DIR = RAW_DIR / "catalog"
DATASET_DIR = RAW_DIR / "datasets"

CATALOG_URL = "https://odre.opendatasoft.com/api/explore/v2.1/catalog/exports/json"
DATASET_URL = "https://odre.opendatasoft.com/api/explore/v2.1/catalog/datasets/{dataset_id}/exports/json"
REQUEST_TIMEOUT_S = 60

DATASET_IDS = [
    "equilibre-national-mensuel-rpt-injection-soutirage",
    "soutirages-regionaux-quotidiens-provisoires-rpt",
    "soutirages-quotidiens-provisoires-rpt-par-section",
]