import pandas as pd
import re

print("📥 Reading dataset...")

df = pd.read_excel("data/raw/Siddharth_Associates_sample data 2.xlsx")

col = "GOODS DESCRIPTION"

print("\n🟩 Using GOODS DESCRIPTION column")

print("\n🔎 Sample descriptions:")
print(df[col].head(20))


def extract_model_number(text):
    match = re.search(r"[A-Za-z0-9\-]+", str(text))
    return match.group(0) if match else ""

def extract_capacity(text):
    match = re.search(r"\b\d+(\.\d+)?\s?(ML|L|LTR|INCH|CM|MM|KG)\b", str(text).upper())
    return match.group(0) if match else ""

def extract_unit_price(text):
    match = re.search(r"USD\s?(\d+(\.\d+)?)", str(text).upper())
    return match.group(1) if match else ""

df["model_number"] = df[col].apply(extract_model_number)
df["capacity_spec"] = df[col].apply(extract_capacity)
df["unit_price_usd"] = df[col].apply(extract_unit_price)

df.to_csv("data/processed/parsed_goods.csv", index=False)

print("\n🎉 Parsing complete — saved to data/processed/parsed_goods.csv")

