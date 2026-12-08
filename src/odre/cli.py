import logging
from odre.catalog import build_summary, download_catalog
from odre.config import DATA_DIR

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger(__name__)

def main() -> None:
    catalog = download_catalog()
    summary = build_summary(catalog)
    out = DATA_DIR / "raw" / "catalog" / "catalog_summary_datasets.csv"
    summary.to_csv(out, index=False)
    log.info("Catalog: %d datasets, summary written to %s", len(summary), out)

if __name__ == "__main__":
    main()
