
from pathlib import Path
import pandas as pd
import json

# ============================================================
# 1. PROJECT PATHS
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

RAW_FILE = PROJECT_ROOT / "data" / "raw" / "Online Retail.csv"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

CLEAN_FILE = PROCESSED_DIR / "retail_transactions_clean.csv"
AUDIT_FILE = PROCESSED_DIR / "cleaning_audit.json"


# ============================================================
# 2. LOAD RAW DATA
# ============================================================

print("\nLoading raw dataset...")

df = pd.read_csv(
    RAW_FILE,
    encoding="ISO-8859-1",
    dtype={
        "InvoiceNo": "string",
        "StockCode": "string",
        "Description": "string",
        "Country": "string"
    }
)

original_rows = len(df)

print(f"Original rows: {original_rows:,}")


# ============================================================
# 3. STANDARDIZE COLUMN VALUES
# ============================================================

df.columns = df.columns.str.strip()

df["InvoiceNo"] = df["InvoiceNo"].str.strip()
df["StockCode"] = df["StockCode"].str.strip()
df["Description"] = df["Description"].str.strip()
df["Country"] = df["Country"].str.strip()

df["InvoiceDate"] = pd.to_datetime(
    df["InvoiceDate"],
    errors="coerce"
)

df["Quantity"] = pd.to_numeric(
    df["Quantity"],
    errors="coerce"
)

df["UnitPrice"] = pd.to_numeric(
    df["UnitPrice"],
    errors="coerce"
)

df["CustomerID"] = pd.to_numeric(
    df["CustomerID"],
    errors="coerce"
).astype("Int64")


# ============================================================
# 4. REMOVE EXACT DUPLICATES
# ============================================================

before_duplicates = len(df)

df = df.drop_duplicates().copy()

duplicates_removed = before_duplicates - len(df)


# ============================================================
# 5. HANDLE MISSING DESCRIPTIONS
# ============================================================

missing_descriptions = df["Description"].isna().sum()

df["Description"] = df["Description"].fillna(
    "Unknown Product"
)


# ============================================================
# 6. CREATE BUSINESS CLASSIFICATION COLUMNS
# ============================================================

# Cancellation invoice indicator
df["IsCancelled"] = (
    df["InvoiceNo"].str.upper().str.startswith("C", na=False)
)

# Negative quantity indicates a return or adjustment
df["IsReturn"] = df["Quantity"] < 0

# Negative price records need separate financial investigation
df["IsNegativePrice"] = df["UnitPrice"] < 0

# Zero-price records are retained but flagged
df["IsZeroPrice"] = df["UnitPrice"] == 0

# Suspected placeholder customer ID.
# This is an analytical assumption, not a confirmed source fact.
df["CustomerID_Analytical"] = df["CustomerID"].astype("string")

df.loc[
    df["CustomerID"] == 15287,
    "CustomerID_Analytical"
] = pd.NA

df["CustomerSegmentID"] = df["CustomerID_Analytical"].fillna(
    "Unknown Customer"
)


# ============================================================
# 7. CREATE REVENUE METRICS
# ============================================================

df["GrossLineValue"] = (
    df["Quantity"] * df["UnitPrice"]
)

# Keep source transaction value unchanged.
# Eligible sales exclude cancellations, returns and invalid prices.
df["IsEligibleSale"] = (
    (~df["IsCancelled"])
    & (~df["IsReturn"])
    & (df["UnitPrice"] > 0)
    & (df["Quantity"] > 0)
)

df["SalesRevenue"] = df["GrossLineValue"].where(
    df["IsEligibleSale"],
    0
)


# ============================================================
# 8. CREATE DATE DIMENSION ATTRIBUTES
# ============================================================

df["OrderDate"] = df["InvoiceDate"].dt.date

df["Year"] = df["InvoiceDate"].dt.year
df["MonthNumber"] = df["InvoiceDate"].dt.month
df["MonthName"] = df["InvoiceDate"].dt.month_name()
df["Quarter"] = df["InvoiceDate"].dt.to_period("Q").astype("string")

df["YearMonth"] = df["InvoiceDate"].dt.to_period("M").astype("string")


# ============================================================
# 9. DATA QUALITY FLAGS
# ============================================================

df["HasValidDate"] = df["InvoiceDate"].notna()

df["HasValidQuantity"] = df["Quantity"].notna()

df["HasValidUnitPrice"] = df["UnitPrice"].notna()

df["HasValidProductCode"] = (
    df["StockCode"].notna()
    & (df["StockCode"] != "")
)


# ============================================================
# 10. CREATE CLEANING AUDIT
# ============================================================

audit = {
    "project": "Enterprise Retail Sales & Business Performance Intelligence",
    "source_file": RAW_FILE.name,
    "original_rows": int(original_rows),
    "rows_after_deduplication": int(len(df)),
    "exact_duplicates_removed": int(duplicates_removed),
    "missing_descriptions_filled": int(missing_descriptions),
    "cancelled_rows": int(df["IsCancelled"].sum()),
    "return_rows": int(df["IsReturn"].sum()),
    "negative_price_rows": int(df["IsNegativePrice"].sum()),
    "zero_price_rows": int(df["IsZeroPrice"].sum()),
    "eligible_sales_rows": int(df["IsEligibleSale"].sum()),
    "unknown_analytical_customer_rows": int(
        (df["CustomerSegmentID"] == "Unknown Customer").sum()
    ),
    "invalid_dates": int((~df["HasValidDate"]).sum()),
    "invalid_quantities": int((~df["HasValidQuantity"]).sum()),
    "invalid_prices": int((~df["HasValidUnitPrice"]).sum()),
    "final_rows": int(len(df))
}


# ============================================================
# 11. EXPORT PROCESSED DATA
# ============================================================

df.to_csv(
    CLEAN_FILE,
    index=False,
    encoding="utf-8-sig"
)

with open(AUDIT_FILE, "w", encoding="utf-8") as file:
    json.dump(audit, file, indent=4)


# ============================================================
# 12. FINAL REPORT
# ============================================================

print("\n" + "=" * 55)
print("DATA CLEANING COMPLETED")
print("=" * 55)

for key, value in audit.items():
    print(f"{key}: {value:,}" if isinstance(value, int) else f"{key}: {value}")

print("\nOutput files:")
print(CLEAN_FILE)
print(AUDIT_FILE)

print("\nCleaning pipeline executed successfully.")
