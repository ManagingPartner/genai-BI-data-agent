import sqlite3
import pandas as pd

# 1. Create a connection to a local SQLite database
conn = sqlite3.connect('sales_data.db')
cursor = conn.cursor()

# 2. Create a Sales table
cursor.execute('''
    CREATE TABLE IF NOT EXISTS sales (
        transaction_id INTEGER PRIMARY KEY,
        date TEXT,
        product_category TEXT,
        region TEXT,
        units_sold INTEGER,
        revenue REAL
    )
''')

# 3. Insert mock records
mock_data = [
    (1, '2026-06-01', 'Electronics', 'North', 15, 4500.00),
    (2, '2026-06-02', 'Clothing', 'South', 45, 1350.00),
    (3, '2026-06-03', 'Electronics', 'East', 10, 3000.00),
    (4, '2026-06-03', 'Furniture', 'North', 5, 2500.00),
    (5, '2026-06-04', 'Clothing', 'North', 30, 900.00),
    (6, '2026-06-05', 'Furniture', 'South', 8, 4000.00),
    (7, '2026-06-05', 'Electronics', 'West', 20, 6000.00),
]

# Clean out any old data and insert fresh records
cursor.execute('DELETE FROM sales')
cursor.executemany('INSERT INTO sales VALUES (?, ?, ?, ?, ?, ?)', mock_data)
conn.commit()

print("🎉 Success! sales_data.db has been created and populated.")
print("Here is a quick look at the records:")
df = pd.read_sql_query("SELECT * FROM sales", conn)
print(df)

conn.close()