import sqlite3

conn = sqlite3.connect("etl.db")
cursor = conn.cursor()

# 1. TABLES
print("\n=== TABLES ===")
tables = cursor.execute(
    "SELECT name FROM sqlite_master WHERE type='table';"
).fetchall()
print(tables)

# 2. SCHEMA
for table in tables:
    table_name = table[0]

    print(f"\n=== SCHEMA: {table_name} ===")
    schema = cursor.execute(f"PRAGMA table_info({table_name});").fetchall()
    print(schema)

    # 3. ROW COUNT
    print(f"\n=== ROW COUNT: {table_name} ===")
    count = cursor.execute(f"SELECT COUNT(*) FROM {table_name};").fetchone()
    print(count)

    # 4. SAMPLE RECORDS
    print(f"\n=== SAMPLE RECORDS: {table_name} ===")
    sample = cursor.execute(
        f"SELECT * FROM {table_name} LIMIT 5;"
    ).fetchall()
    for row in sample:
        print(row)

conn.close()