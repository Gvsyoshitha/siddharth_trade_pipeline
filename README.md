📦 siddharth_trade_pipeline
📌 Project Summary

This project analyzes India’s import trade data from 2017–2025 and builds a complete pipeline including:

Parsing & cleaning raw data

Feature engineering

Storing data in SQLite DB

Performing SQL analytics

Generating export files for dashboards

Creating visual dashboards for insight discovery

🧩 Project Structure

siddharth_trade_pipeline/
├─ data/
│  ├─ raw/
│  │  └─ trade_data_2017_2025.csv
│  └─ processed/
│     └─ trade_cleaned.csv
├─ notebooks/
│  ├─ 01_data_inspection.ipynb
│  ├─ 02_parsing_and_cleaning.ipynb
│  └─ 03_feature_engineering.ipynb
├─ src/
│  ├─ parsing/
│  │  └─ parse_goods_description.py
│  ├─ cleaning/
│  │  └─ clean_base.py
│  ├─ feature_engineering/
│  │  └─ features.py
│  └─ db/
│     └─ load_to_db.py
├─ sql/
│  ├─ schema.sql
│  ├─ macro_trends.sql
│  ├─ pareto_hsn.sql
│  └─ supplier_analysis.sql
├─ dashboards/
│  ├─ trade_dashboard.pbix   (or .twb)
│  └─ exports/
│     └─ trade_dashboard.pdf
└─ docs/
   └─ assignment_reference.md  

   🏗️ Data Pipeline Steps
✔️ Step 1 — Parsing

Extracts the embedded product info & descriptions using NLP-based text processing.

Script:
src/parsing/parse_goods_description.py

✔️ Step 2 — Data Cleaning

Fixes:

missing values

inconsistent units

date formats

duplicate entries

Notebook:
notebooks/02_parsing_and_cleaning.ipynb

✔️ Step 3 — Feature Engineering

Creates new analytical fields:

standardized model code

supplier code normalization

derived categories

monthly aggregations

Notebook:
notebooks/03_feature_engineering.ipynb

✔️ Step 4 — Database Storage

Loads data into SQLite DB

Script:

src/db/load_to_db.py


Database file:

data/trade_data.db

✔️ Step 5 — SQL Analytics

Examples in folder:

sql/

Including:

total exports per month

breakdown by HS Code

supplier level analysis

✔️ Step 6 — Dashboard Export Files

Prepared CSVs for BI dashboards:

dashboards/exports/export_monthly.csv
dashboards/exports/export_by_hs_code.csv
dashboards/exports/export_by_supplier.csv

📊 Dashboard (Power BI / Tableau)

The dashboard answers:

Which HS codes contribute the most import value?

Which suppliers dominate transactions?

What is the monthly trend of import value?

How do quantities & values correlate?

🚀 How to Run Locally
1️⃣ Install Python dependencies
pip install pandas numpy sqlite3

2️⃣ Run cleaning & feature pipeline
python src/cleaning/clean_base.py
python src/feature_engineering/features.py

3️⃣ Load into database
python src/db/load_to_db.py

4️⃣ Run SQL queries

Use:

VS Code SQLTools extension
or

DB Browser for SQLite

👤 Author

Yoshitha (Gvsyoshitha)
GitHub: https://github.com/Gvsyoshitha

📝 License

This project is for academic & research purposes.

DONE ✔️
