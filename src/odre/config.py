import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = Path(os.getenv("ODRE_DATA_DIR", PROJECT_ROOT / "data"))

CATALOG_URL = "https://odre.opendatasoft.com/api/explore/v2.1/catalog/exports/json"
DATASET_URL = "https://odre.opendatasoft.com/api/explore/v2.1/catalog/datasets/{dataset_id}/exports/json"
REQUEST_TIMEOUT_S = 60

DATASET_IDS = [
    "courbes-de-production-mensuelles-eolien-solaire-complement-de-remuneration",
    "parc-national-annuel-prod-eolien-solaire",
    "prod-region-annuelle-filiere",
    "production-regionale-mensuelle-filiere",
]