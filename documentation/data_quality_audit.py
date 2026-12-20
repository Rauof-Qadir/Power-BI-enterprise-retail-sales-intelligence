
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "raw" / "Online Retail.csv"

df = pd.read_csv(DATA_PATH, encoding="ISO-8859-1")

# Normalize columns for analysis
df["InvoiceNo"] = df["InvoiceNo"].astype(str).str.strip()
df["InvoiceDate"] = pd.to_datetime(
    df["InvoiceDate"], errors="coerce"
)

# Business exception flags
cancelled = df["InvoiceNo"].str.upper().str.startswith("C")
negative_qty = df["Quantity"] < 0
zero_qty = df["Quantity"] == 0
negative_price = df["UnitPrice"] < 0
zero_price = df["UnitPrice"] == 0
missing_description = df["Description"].isna()
missing_customer = df["CustomerID"].isna()
invalid_dates = df["InvoiceDate"].isna()
duplicates = df.duplicated(keep="first")

print("=" * 65)
print("RETAIL DATA QUALITY AUDIT")
print("=" * 65)

print("\n1. TRANSACTION EXCEPTIONS")
print("Cancelled invoice rows:", cancelled.sum())
print("Negative quantity rows:", negative_qty.sum())
print("Zero quantity rows:", zero_qty.sum())
print("Negative unit price rows:", negative_price.sum())
print("Zero unit price rows:", zero_price.sum())

print("\n2. DATA COMPLETENESS")
print("Missing descriptions:", missing_description.sum())
print("Missing customer IDs:", missing_customer.sum())
print("Invalid invoice dates:", invalid_dates.sum())

print("\n3. DUPLICATE ANALYSIS")
print("Exact duplicate rows:", duplicates.sum())
print("Rows remaining if exact duplicates removed:",
      len(df) - duplicates.sum())

print("\n4. INVOICE ANALYSIS")
print("Total distinct invoices:", df["InvoiceNo"].nunique())
print("Cancelled distinct invoices:", df.loc[cancelled, "InvoiceNo"].nunique())
print("Non-cancelled distinct invoices:",
      df.loc[~cancelled, "InvoiceNo"].nunique())

print("\n5. QUANTITY DISTRIBUTION")
print("Positive quantity rows:", (df["Quantity"] > 0).sum())
print("Negative quantity rows:", negative_qty.sum())

print("\n6. UNIT PRICE DISTRIBUTION")
print(df["UnitPrice"].describe().to_string())

print("\n7. EXCEPTION OVERLAP")
print("Cancelled AND negative quantity:",
      (cancelled & negative_qty).sum())
print("Non-cancelled AND negative quantity:",
      (~cancelled & negative_qty).sum())
print("Negative quantity AND positive price:",
      (negative_qty & (df["UnitPrice"] > 0)).sum())

print("\n8. SAMPLE CANCELLED TRANSACTIONS")
print(df.loc[cancelled].head(10).to_string(index=False))

print("\n9. SAMPLE NEGATIVE QUANTITY TRANSACTIONS")
print(df.loc[negative_qty].head(10).to_string(index=False))

print("\n10. SAMPLE ZERO / NEGATIVE PRICE TRANSACTIONS")
print(df.loc[zero_price | negative_price].head(10).to_string(index=False))

print("\n" + "=" * 65)
print("AUDIT COMPLETED")
print("=" * 65)
