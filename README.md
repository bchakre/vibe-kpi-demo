# vibe-kpi-demo

A beginner-friendly Applied Analytics mini project demonstrating ETL, SQLite, and SQL injection prevention.

## Setup

```bash
# Install dependencies
pip install -r requirements.txt

# Run ETL to load CSV into SQLite
python src/etl_load_sqlite.py

# Run KPI script
python src/kpi_city.py

# Run tests
pytest tests/test_kpi_city.py
```

## Project Structure

- `data/raw/customers_raw.csv` - Sample customer data
- `data/db/analytics.db` - SQLite database
- `src/etl_load_sqlite.py` - ETL script to load CSV into SQLite
- `src/kpi_city.py` - KPI calculation with parameterized SQL
- `tests/test_kpi_city.py` - Pytest tests for KPI script