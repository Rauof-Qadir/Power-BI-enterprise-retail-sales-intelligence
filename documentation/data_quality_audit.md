# Retail Data Quality Audit

## Project
**Enterprise Retail Sales & Business Performance Intelligence**

**Dataset:** Online Retail Transactions
**Source:** Kaggle — Online Retail Transactions Dataset
**Raw Records:** 541,909
**Original Columns:** 8
**Coverage:** December 2010 – December 2011

---

## 1. Initial Data Profiling

| Metric | Result |
|---|---:|
| Total records | 541,909 |
| Total columns | 8 |
| Unique invoices | 25,900 |
| Unique products | 4,070 |
| Distinct CustomerID values | 4,372 |
| Countries | 38 |
| Exact duplicate rows | 5,268 |
| Missing descriptions | 1,454 |

## 2. Data Quality Findings

| Issue | Records | Finding |
|---|---:|---|
| Exact duplicates | 5,268 | Duplicate records identified |
| Missing descriptions | 1,454 | All overlap with zero-price records |
| Cancelled invoice rows | 9,288 | 3,836 distinct cancelled invoices |
| Negative quantities | 10,624 | Includes cancellations and other adjustments |
| Zero unit prices | 2,515 | Requires business classification |
| Negative unit prices | 2 | Accounting adjustments |
| Missing CustomerID | 0 | Potential placeholder issue identified |
| Invalid invoice dates | 0 | No parsing failures detected |

## 3. CustomerID Integrity Investigation

CustomerID `15287` has 135,101 associated rows.

Additional findings:

- 3,713 distinct invoices.
- 3,811 distinct products.
- Transactions across 9 countries.
- 1,454 missing product descriptions.
- 384 cancelled invoice rows.

**Assessment:** CustomerID 15287 is suspected to be a placeholder for missing customer identities.

**Decision:** Preserve the original identifier in raw data. Create an analytical customer classification that maps this suspected placeholder to `Unknown Customer`. Validate this assumption against the original source before treating it as confirmed.

## 4. Cancellation and Return Analysis

- Cancelled invoice rows: 9,288.
- Distinct cancelled invoices: 3,836.
- Negative quantity rows: 10,624.
- Negative quantity rows outside cancelled invoices: 1,336.

Cancelled transactions and other negative-quantity adjustments must be analyzed separately.

## 5. Financial Exceptions

Two transactions contain negative unit prices.

Both records have the description `Adjust bad debt`, with a unit price of -11,062.06.

These are accounting adjustments, not ordinary product sales.

Zero-price transactions must be investigated separately rather than automatically deleted.

## 6. Duplicate Analysis

- Exact duplicate records: 5,268.
- Rows participating in duplicate groups: 10,147.
- Rows remaining after removing exact extra copies: 536,641.

Only exact duplicate rows will be removed from the analytical copy. Similar-looking transactions will not be removed without evidence.

## 7. Approved Cleaning Strategy

| Data issue | Planned treatment |
|---|---|
| Exact duplicates | Remove exact extra copies |
| Cancelled invoices | Exclude from completed-sales KPIs; preserve for cancellation analysis |
| Negative quantities | Preserve for returns and adjustments analysis |
| Zero unit prices | Flag and investigate |
| Negative unit prices | Isolate accounting adjustments |
| Missing descriptions | Preserve StockCode and flag |
| Suspected placeholder CustomerID | Map to Unknown Customer analytically |
| Invalid dates | Exclude from date-dependent analysis if discovered |

## 8. Data Governance Rules

1. Never modify the original raw CSV.
2. Maintain separate raw and processed datasets.
3. Document every exclusion and transformation.
4. Reconcile record counts before and after cleaning.
5. Do not invent product costs or profitability figures.
6. Keep returns, cancellations and accounting adjustments distinguishable.

## 9. Current Audit Status

**Initial profiling:** Completed
**Exception investigation:** Completed
**CustomerID anomaly:** Investigated; source validation pending
**Cleaning rules:** Proposed
**Production cleaning pipeline:** Pending

---

**Prepared for:** Enterprise Retail Sales & Business Performance Intelligence
**Stage:** Data Profiling & Quality Assessment


## 8. Cleaning Pipeline Execution Results

### Execution Summary

| Metric | Result |
|---|---:|
| Original records | 541,909 |
| Exact duplicate copies removed | 5,268 |
| Final cleaned records | 536,641 |
| Missing descriptions handled | 1,454 |
| Cancelled transaction rows | 9,251 |
| Negative quantity rows | 10,587 |
| Negative price rows | 2 |
| Zero price rows | 2,510 |
| Eligible sales rows | 524,878 |

### Reconciliation Validation

All four exception counts were reconciled against the raw dataset after exact duplicate removal.

| Check | Expected | Actual | Result |
|---|---:|---:|---|
| Cancelled rows | 9,251 | 9,251 | PASS |
| Negative quantity rows | 10,587 | 10,587 | PASS |
| Zero price rows | 2,510 | 2,510 | PASS |
| Negative price rows | 2 | 2 | PASS |

### Output Artifacts

- `data/processed/retail_transactions_clean.csv`
- `data/processed/cleaning_audit.json`
- `documentation/clean_data.py`

### Important Business Rules

- Raw source data remains unchanged.
- Exact duplicate copies are removed.
- Cancellation and return records are retained and flagged.
- Zero-price and negative-price transactions are retained and flagged.
- Missing descriptions are labeled `Unknown Product`.
- CustomerID 15287 is treated as a suspected placeholder only in the analytical customer classification. This remains an unverified assumption.
- Revenue eligibility is explicitly defined; it is not equivalent to profit.
- Product cost and profit are not calculated because reliable cost data is unavailable.
