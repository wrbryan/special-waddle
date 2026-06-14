import duckdb

con = duckdb.connect("lab.duckdb")

# 1) Net by category (expenses negative, income positive)
by_category = con.sql("""
    SELECT
        category,
        SUM(amount) AS net_amount,
        -SUM(CASE WHEN amount < 0 THEN amount ELSE 0 END) AS total_spent,
        SUM(CASE WHEN amount > 0 THEN amount ELSE 0 END) AS total_income
    FROM transactions
    GROUP BY category
    ORDER BY total_spent DESC;
""").df()

print("=== Category summary ===")
print(by_category)

# 2) Monthly summary (year-month)
monthly = con.sql("""
    SELECT
        strftime(date, '%Y-%m') AS year_month,
        SUM(amount) AS net,
        -SUM(CASE WHEN amount < 0 THEN amount ELSE 0 END) AS expenses,
        SUM(CASE WHEN amount > 0 THEN amount ELSE 0 END) AS income
    FROM transactions
    GROUP BY year_month
    ORDER BY year_month;
""").df()

print("\n=== Monthly summary ===")
print(monthly)