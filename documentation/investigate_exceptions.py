
import pandas as pd
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
PATH = BASE / "data" / "raw" / "Online Retail.csv"

df = pd.read_csv(PATH, encoding="ISO-8859-1")

print("=" * 65)
print("RETAIL DATA EXCEPTION INVESTIGATION")
print("=" * 65)

# 1. Customer ID investigation
print("\n1. CUSTOMER ID")
print("Missing IDs:", df["CustomerID"].isna().sum())
print("Unique IDs:", df["CustomerID"].nunique())
print("Customer 15287 rows:",
      (df["CustomerID"] == 15287).sum())

# 2. Negative prices
print("\n2. NEGATIVE PRICE RECORDS")
print(df[df["UnitPrice"] < 0].to_string(index=False))

# 3. Zero price records
print("\n3. ZERO PRICE ANALYSIS")
zero = df[df["UnitPrice"] == 0]
print("Zero price rows:", len(zero))
print("Missing description:", zero["Description"].isna().sum())
print("Positive quantity:", (zero["Quantity"] > 0).sum())
print("Negative quantity:", (zero["Quantity"] < 0).sum())
print("Unique products:", zero["StockCode"].nunique())

# 4. Missing description analysis
print("\n4. MISSING DESCRIPTION")
missing = df[df["Description"].isna()]
print("Rows:", len(missing))
print("Zero price:", (missing["UnitPrice"] == 0).sum())
print("Positive quantity:", (missing["Quantity"] > 0).sum())
print("Negative quantity:", (missing["Quantity"] < 0).sum())
print("Unique stock codes:", missing["StockCode"].nunique())

# 5. Duplicate investigation
print("\n5. DUPLICATE RECORDS")
duplicates = df[df.duplicated(keep=False)]
print("Rows involved in duplicate groups:", len(duplicates))
print("Duplicate invoice count:", duplicates["InvoiceNo"].nunique())
print("Duplicate product count:", duplicates["StockCode"].nunique())

# 6. Cancellation investigation
print("\n6. CANCELLATION PATTERNS")
cancel = df[df["InvoiceNo"].astype(str).str.startswith("C")]
print("Cancellation rows:", len(cancel))
print("Cancellation invoices:", cancel["InvoiceNo"].nunique())
print("Cancellation quantity total:", cancel["Quantity"].sum())

# 7. Overall data flags
print("\n7. OVERLAPPING EXCEPTIONS")
print("Zero price AND missing description:",
      ((df["UnitPrice"] == 0) & df["Description"].isna()).sum())

print("Negative quantity AND cancellation:",
      ((df["Quantity"] < 0) &
       df["InvoiceNo"].astype(str).str.startswith("C")).sum())

print("\nINVESTIGATION COMPLETED")
print("=" * 65)
