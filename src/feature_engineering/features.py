import pandas as pd

df = pd.read_csv("data/processed/clean_base.csv")

# Print column names to verify
print("\n📌 Available columns:")
for col in df.columns:
    print("-", col)

# Use correct column names
df["price_per_unit"] = df["TOTAL VALUE_USD"] / df["QUANTITY"]

df.to_csv("data/processed/features_added.csv", index=False)
print("\n🎉 Features engineering complete — saved to data/processed/features_added.csv")
