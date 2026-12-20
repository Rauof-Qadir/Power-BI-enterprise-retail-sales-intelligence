
import pandas as pd
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
PATH = BASE / "data" / "raw" / "Online Retail.csv"

df = pd.read_csv(PATH, encoding="ISO-8859-1")

target = df[df["CustomerID"] == 15287]

print("=" * 65)
print("CUSTOMER ID INTEGRITY INVESTIGATION")
print("=" * 65)

print("\n1. CUSTOMER 15287 PROFILE")
print("Rows:", len(target))
print("Unique invoices:", target["InvoiceNo"].nunique())
print("Unique products:", target["StockCode"].nunique())
print("Unique dates:", target["InvoiceDate"].nunique())
print("Countries:", target["Country"].nunique())

print("\n2. COUNTRY DISTRIBUTION")
print(target["Country"].value_counts().head(10))

print("\n3. DESCRIPTION COMPLETENESS")
print(target["Description"].isna().sum())

print("\n4. INVOICE NUMBER PATTERNS")
print("Cancelled invoices:",
      target["InvoiceNo"].astype(str).str.startswith("C").sum())

print("\n5. CUSTOMER TRANSACTION SAMPLE")
print(target.head(15).to_string(index=False))

print("\n6. CUSTOMER FREQUENCY COMPARISON")
print(df["CustomerID"].value_counts().head(10))

print("\n7. CUSTOMER 15287 DATE RANGE")
print("First:", target["InvoiceDate"].min())
print("Last:", target["InvoiceDate"].max())

print("\nINVESTIGATION COMPLETED")
print("=" * 65)
