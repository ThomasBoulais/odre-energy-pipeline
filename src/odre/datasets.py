import logging
from pathlib import Path

from odre.client import fetch_bytes
from odre.config import DATASET_DIR, DATASET_IDS, DATASET_URL

log = logging.getLogger(__name__)

def download_dataset(dataset_id: str, out_dir: Path | None = None) -> Path:
    out_dir = out_dir or DATASET_DIR
    out_dir.mkdir(parents=True, exist_ok=True)

    payload = fetch_bytes(DATASET_URL.format(dataset_id=dataset_id))

    target = out_dir / f"{dataset_id}.json"
    tmp = target.with_name(target.name + ".tmp")
    tmp.write_bytes(payload) # store the response exactly as received
    tmp.replace(target)
    return target


def download_datasets(dataset_ids: list[str] | None = None,
                      out_dir: Path | None = None) -> list[Path]:
    saved, failed = [], []
    for dataset_id in dataset_ids or DATASET_IDS:
        try:
            saved.append(download_dataset(dataset_id=dataset_id, out_dir=out_dir))
        except Exception:
            log.exception("Failed to download dataset %s", dataset_id)
            failed.append(dataset_id)
    
    if failed:
        raise RuntimeError(f"{len(failed)} datasets(s) failed: {failed}")
    return saved
