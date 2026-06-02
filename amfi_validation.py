import pandas as pd

fund_master = pd.read_csv("data/raw/_01_fund_master.csv")
nav_history = pd.read_csv("data/raw/_02_nav_history.csv")

master_codes = set(fund_master["amfi_code"])
nav_codes = set(nav_history["amfi_code"])

missing_codes = master_codes - nav_codes

print("Missing Codes:", missing_codes)
print("Total Missing:", len(missing_codes))