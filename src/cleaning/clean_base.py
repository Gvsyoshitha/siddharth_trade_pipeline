import pandas as pd

print("🔍 Reading processed dataset...")
df = pd.read_csv("data/processed/parsed_goods.csv")

print("\n🟩 Available columns:")
for col in df.columns:
    print(" -", col)

print("\n✔ Using correct column name: 'GOODS DESCRIPTION'")

# Clean column — uppercase + strip whitespace
df['GOODS DESCRIPTION'] = df['GOODS DESCRIPTION'].astype(str).str.strip().str.upper()

# Clean rest of dataframe
df = df.applymap(lambda x: x.strip() if isinstance(x, str) else x)

# Save cleaned file
df.to_csv("data/processed/clean_base.csv", index=False)

print("\n🎉 Cleaning complete — saved to data/processed/clean_base.csv")
