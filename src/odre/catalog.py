import json
import pandas as pd
from odre.client import fetch_json
from odre.config import CATALOG_URL, DATA_DIR

CATALOG_DIR = DATA_DIR / "raw" / "catalog"

def download_catalog() -> list[dict]:
    catalog = fetch_json(CATALOG_URL)
    CATALOG_DIR.mkdir(parents=True, exist_ok=True)
    path = CATALOG_DIR / "catalog_datasets.json"
    path.write_text(json.dumps(catalog, ensure_ascii=False, indent=2), encoding="utf-8")
    return catalog

def build_summary(catalog: list[dict]) -> pd.DataFrame:
    rows = []
    for ds in catalog:
        default = (ds.get("metas") or {}).get("default") or {}
        rows.append({
            "dataset_id": ds.get("dataset_id"),
            "title": default.get("title"),
            "description": default.get("description"),
        })
    return pd.DataFrame(rows)
