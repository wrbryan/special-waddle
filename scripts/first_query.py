import duckdb

con = duckdb.connect("lab.duckdb")
result = con.sql("""
    SELECT 'DuckDB in VS Code' AS msg
""").df()

print(result)