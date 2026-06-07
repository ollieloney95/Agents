# Models

Python agent-based models for the book. Each subdirectory is a self-contained model for one case study.

## Setup (one-time)

```bash
cd models/
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Models

| Directory | Case study |
|---|---|
| `fashion_brand/` | [[../03 - Case Studies/Fashion Brand Lifecycle\|Fashion Brand Lifecycle]] |

## Running a model

```bash
cd models/
source .venv/bin/activate
python fashion_brand/run.py
```

Output (charts, data) is written to `<model>/output/`.

## Stack

- **[Mesa](https://mesa.readthedocs.io)** — Python ABM framework (agents, grid, data collection)
- **NumPy / Pandas** — numerics and data
- **Matplotlib** — charts
- **Jupyter** — notebooks for exploration (`jupyter notebook`)
