import pandas as pd
import os

os.makedirs("data/processed", exist_ok=True)

nav = pd.read_csv("data/raw/_02_nav_history.csv")

print("Columns:")
print(nav.columns)

print("Original Shape:", nav.shape)

nav = nav.drop_duplicates()

nav = nav.ffill()

nav.to_csv(
    "data/processed/cleaned_nav_history.csv",
    index=False
)

print("Cleaned Shape:", nav.shape)
print("Cleaning completed successfully")