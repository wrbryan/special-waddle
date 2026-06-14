# duckdb-lab

A small DuckDB project for financial data analysis.

## Repository

This project was added to the GitHub repository: https://github.com/wrbryan/special-waddle

## Contents

- `data/transactions.csv` — sample transaction data imported into DuckDB.
- `scripts/finance_setup.py` — loads `transactions.csv` into a DuckDB database file (`lab.duckdb`).
- `scripts/finance_reports.py` — generates financial summary reports from DuckDB.
- `scripts/first_query.py` — simple DuckDB query example.
- `notebooks/intro.ipynb` — Jupyter notebook for interactive exploration.
- `.gitignore` — excludes `lab.duckdb`, VS Code settings, and Python/Jupyter artifacts.

## Usage

1. Install dependencies (e.g. DuckDB):
   ```bash
   pip install duckdb
   ```

2. Load the CSV into DuckDB:
   ```bash
   python scripts/finance_setup.py
   ```

3. Run the report script:
   ```bash
   python scripts/finance_reports.py
   ```

4. Explore interactively in `notebooks/intro.ipynb`.

## Notes

- `lab.duckdb` is intentionally excluded from version control because it is a generated database file.
- The Perplexity guide used for this project is available at:
  https://www.perplexity.ai/search/18801c49-d186-474e-bf19-f8fbf9634f6b
