# ODRÉ Energy Pipeline

A small, tested Python pipeline that downloads public French energy datasets from the [Open Data Réseau Énergie (ODRÉ)](https://odre.opendatasoft.com) portal and stores them locally as raw files. It is built as a learning project in data engineering, and it is structured so it can later move to Databricks.

The project follows electricity flowing through the national transmission network (Réseau Public de Transport, or RPT). It tracks how much energy each source injects into the grid, such as nuclear, hydro, wind, and solar, and how much is withdrawn by consumers, pumped storage, and batteries. This makes it useful for studying solar output in the context of total national supply and demand.

## What it does

1. **Lists** the datasets available in the ODRÉ catalog and saves a catalog snapshot.
2. **Downloads** a set of solar and wind production datasets as JSON.
3. **Stores** each raw response unchanged, so every later step can be re-run from the original data.

## Requirements

- Python 3.10 or newer
- An internet connection (only for the download step and the optional live tests)
- Git

## Quick start

```bash
# 1. Clone the repository
git clone https://github.com/ThomasBoulais/odre-energy-pipeline.git
cd odre-energy-pipeline

# 2. Create and activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate        # On Windows: .venv\Scripts\activate

# 3. Install the package and its development tools
python -m pip install -e ".[dev]"

# 4. Run the test suite to confirm everything works
pytest
```

## Usage

Download the catalog and preselected datasets:

```bash
python3 -m odre.cli
```

Downloaded files are saved in `data/raw/`. Re-running a command overwrites the existing files, so the results are always fresh.

## Configuration

All settings live in `src/odre/config.py`. You can change where data is stored without editing any code, using an environment variable:

| Variable | Default | Purpose |
|---|---|---|
| `ODRE_DATA_DIR` | `<project root>/data` | Folder where raw and processed data are written |

For example:

```bash
export ODRE_DATA_DIR=/tmp/odre-data
odre download
```

This project does not need any API keys, but if you add some later, put them in a `.env` file, which is already listed in `.gitignore`.

## Project structure

```text
odre-energy-pipeline/
├── src/odre/            # Package source code
│   ├── config.py        # URLs, paths, and timeouts (single source of truth)
│   ├── client.py        # HTTP client with retries and timeouts
│   ├── catalog.py       # Catalog listing and summary export
│   ├── datasets.py      # Dataset download logic
│   ├── cli.py           # Command-line entry point
│   └── __init__.py
├── tests/               # pytest test suite
├── data/
│   ├── raw/             # Downloaded files, unchanged from the source
│   └── processed/       # Cleaned data (reserved for later steps)
├── pyproject.toml       # Dependencies and project metadata
└── README.md
```

## Data sources

| Dataset ID | Granularity | What it contains | Key fields |
|---|---|---|---|
| `equilibre-national-mensuel-rpt-injection-soutirage` | Monthly, national | The monthly balance of electricity injected into and withdrawn from the RPT, split by source (nuclear, fossil thermal, hydro, wind, solar, bioenergy) | `mois` (`YYYY-MM`), `injections_nettes_rpt_*_mwh`, `soutirages_nettes_rpd_mwh`, `energie_soutiree_par_le_pompage_mwh`, `energie_soutiree_par_le_stockage_mwh` |
| `soutirages-regionaux-quotidiens-provisoires-rpt` | Daily, half-hourly, by region | Provisional electricity withdrawals from the RPT, by economic sector and voltage level | `date` (`YYYY-MM-DD`), `secteur_activite_economique`, `code_tension`, `libelle_tension`, `00h00` to `23h30` |
| `soutirages-quotidiens-provisoires-rpt-par-section` | Daily, half-hourly, by grid section | Provisional electricity withdrawals by grid section, economic sector, and voltage level, with a daily energy total | `date`, `secteur_activite_economique`, `code_tension`, `libelle_tension`, `00h00` to `23h30`, `nombre_de_points_de_soutirage`, `energie_journaliere`, `qualite` |

The API is documented at the ODRÉ portal. Check each dataset's licence on its page before reusing the data outside this project.

## Testing

Tests run without touching the network or your real data folder. Each test uses a temporary folder and fake HTTP responses.

```bash
pytest              # Fast, offline tests
pytest -m network   # Optional live checks against real ODRÉ API
```

## Troubleshooting

**`error: externally-managed-environment` when installing packages**  
You are using the system Python instead of the virtual environment. Activate `.venv` first, then run the install command again.

**`ModuleNotFoundError: No module named 'odre'`**  
The package is not installed in the active environment. Run `python -m pip install -e ".[dev]"` from the project root.

**Tests pass locally but a download fails**  
The ODRÉ service may be temporarily unavailable. The client retries automatically for server errors, but a persistent failure will still show up in the logs.

## Roadmap

- [ ] Clean and validate the raw data into `data/processed/`
- [ ] Add a `manifest.json` that records checksums and download times
- [ ] Port the pipeline to Databricks with Unity Catalog Volumes for storage

## Contributing

1. Create a branch from `main`.
2. Add or update tests for any change in behaviour.
3. Run `pytest` before opening a pull request.
