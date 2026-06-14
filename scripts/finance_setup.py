import duckdb

# Connect to your existing DB file
con = duckdb.connect("lab.duckdb")

# Create a table from the CSV (overwrite if it exists)
con.sql("""
    CREATE OR REPLACE TABLE transactions AS
    SELECT
        CAST(date AS DATE) AS date,
        description,
        category,
        CAST(amount AS DOUBLE) AS amount
    FROM read_csv_auto('data/transactions.csv', header=True);
""")

# Quick sanity check: show first few rows
print(con.sql("SELECT * FROM transactions LIMIT 5").df())