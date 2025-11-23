import pandas as pd
import sqlite3
import os

print("📥 Loading cleaned dataset into database...")

# Load final CSV
df = pd.read_csv("data/processed/features_added.csv")

# Create DB file
db_path = "data/trade_data.db"
conn = sqlite3.connect(db_path)

# Write into SQL table
df.to_sql("trade_data", conn, if_exists="replace", index=False)

conn.close()

print("✅ SUCCESS — Data loaded into SQLite DB ✔")
print(f"📦 DB saved to: {db_path}")
