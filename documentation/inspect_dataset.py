
import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "raw" / "Online Retail.csv"

print("=" * 65)
print("ENTERPRISE RETAIL INTELLIGENCE")
print("INITIAL DATASET INSPECTION")
print("=" * 65)

# 1. Load dataset
df = pd.read_csv(DATA_PATH, encoding="ISO-8859-1")

# 2. Basic information
print("\n1. DATASET DIMENSIONS")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# 3. Column names
print("\n2. COLUMN NAMES")
print(df.columns.tolist())

# 4. Data types
print("\n3. DATA TYPES")
print(df.dtypes)

# 5. Missing values
print("\n4. MISSING VALUES")
print(df.isnull().sum())

# 6. Duplicate records
print("\n5. DUPLICATE RECORDS")
print(df.duplicated().sum())

# 7. Sample records
print("\n6. FIRST 5 RECORDS")
print(df.head().to_string())

# 8. Numerical statistics
print("\n7. NUMERICAL SUMMARY")
print(df.describe().to_string())

# 9. Unique values
print("\n8. UNIQUE VALUES")
for col in df.columns:
    print(f"{col}: {df[col].nunique()}")

# 10. Date range
df["InvoiceDate"] = pd.to_datetime(
    df["InvoiceDate"],
    errors="coerce"
)

print("\n9. DATE RANGE")
print("Start:", df["InvoiceDate"].min())
print("End:", df["InvoiceDate"].max())

print("\n" + "=" * 65)
print("INSPECTION COMPLETED")
print("=" * 65)
