# 🛍️ Enterprise Retail Sales & Business Performance Intelligence

<p align="center">
  <strong>An End-to-End Retail Analytics & Business Intelligence Project</strong><br/>
  Transforming raw retail transactions into actionable business insights using Python, Power Query, DAX, and Power BI.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Project-Portfolio%20Flagship-6C63FF?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Domain-Retail%20Analytics-0A9396?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Status-Completed-2D9D78?style=for-the-badge" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white" />
  <img src="https://img.shields.io/badge/Power%20BI-F2C811?style=flat-square&logo=powerbi&logoColor=black" />
  <img src="https://img.shields.io/badge/Power%20Query-5A2D82?style=flat-square&logo=powerbi&logoColor=white" />
  <img src="https://img.shields.io/badge/DAX-217346?style=flat-square&logo=microsoft-excel&logoColor=white" />
  <img src="https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white" />
  <img src="https://img.shields.io/badge/GitHub-181717?style=flat-square&logo=github&logoColor=white" />
</p>

---

## 📌 Project Overview

**Enterprise Retail Sales & Business Performance Intelligence** is an end-to-end Business Intelligence project designed to transform raw online retail transaction data into meaningful business insights.

The project follows a practical analytics workflow, starting with raw data inspection and quality auditing, followed by data cleaning, transformation, dimensional modeling, DAX calculations, and interactive Power BI dashboards.

The objective is to help business stakeholders understand sales performance, product contribution, customer purchasing behavior, geographic performance, and revenue trends.

## 🎯 Business Objectives

- Analyze overall retail sales and order performance.
- Monitor revenue trends over time.
- Identify top-performing products.
- Understand customer purchasing behavior and repeat purchasing.
- Compare revenue and customer distribution across countries.
- Evaluate revenue contribution and average transaction value.
- Build an interactive reporting solution for business decision-making.

## 🧰 Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data inspection, auditing, and preprocessing |
| Pandas | Data manipulation and cleaning |
| NumPy | Numerical operations |
| Power Query | Data transformation inside Power BI |
| Power BI Desktop | Interactive dashboards and reporting |
| DAX | Business KPIs and analytical calculations |
| Git & GitHub | Version control and project documentation |

## 🔄 End-to-End Project Workflow

```mermaid
flowchart TD
    A["Raw Retail Dataset<br/>Online Retail CSV"] --> B["Data Inspection<br/>Python & Pandas"]
    B --> C["Data Quality Audit<br/>Missing Values, Duplicates & Exceptions"]
    C --> D["Data Cleaning<br/>Reproducible Python Pipeline"]
    D --> E["Cleaned Transaction Dataset"]
    E --> F["Power Query<br/>Transformation & Preparation"]
    F --> G["Data Modeling<br/>Fact & Dimension Tables"]
    G --> H["DAX Measures<br/>Business KPIs & Time Intelligence"]
    H --> I["Power BI Dashboards"]
    I --> J["Business Analysis<br/>Insights & Decision Support"]
```

## 📂 Dataset Information

**Dataset:** Online Retail Transactions Dataset

**Source:** [Kaggle — Online Retail Transactions Dataset](https://www.kaggle.com/datasets/abhishekrp1517/online-retail-transactions-dataset)

The dataset contains online retail transaction records with information about invoices, products, quantities, prices, customers, dates, and countries.

### Dataset Structure

| Attribute | Description |
|---|---|
| InvoiceNo | Transaction or invoice identifier |
| StockCode | Product identifier |
| Description | Product description |
| Quantity | Quantity purchased or adjusted |
| InvoiceDate | Transaction date and time |
| UnitPrice | Unit selling price |
| CustomerID | Customer identifier |
| Country | Customer's country |

**Original dataset size:** 541,909 rows and 8 columns.

The raw dataset is kept separate from the processed dataset to preserve reproducibility.

## 🧹 Data Quality & Cleaning

Data quality was investigated before building the reporting model.

The cleaning pipeline addresses:

- Exact duplicate transaction removal.
- Missing product description handling.
- Date and numeric data type validation.
- Cancelled invoice identification.
- Negative quantity and return identification.
- Negative and zero unit-price investigation.
- Analytical customer classification.
- Revenue calculation for eligible sales.
- Date attributes for time-based analysis.

### Cleaning Summary

| Metric | Result |
|---|---:|
| Original rows | 541,909 |
| Exact duplicate rows removed | 5,268 |
| Rows after deduplication | 536,641 |
| Missing descriptions handled | 1,454 |
| Invalid dates | 0 |
| Invalid quantities | 0 |
| Invalid prices | 0 |
| Final cleaned rows | 536,641 |

A separate audit report and JSON output document the cleaning results and reconciliation checks.

**Important:** Customer identifier `15287` is treated as an unknown customer in the analytical customer classification. This is an unverified assumption, not a confirmed source-data fact.

## 🏗️ Data Modeling

The Power BI model separates transaction-level facts from descriptive dimensions.

### Model Tables

| Table | Purpose |
|---|---|
| FactSales | Transaction-level sales and adjustment records |
| DimProduct | Product-level attributes |
| DimCustomer | Customer-level attributes |
| DimGeography | Country-level attributes |
| DimDate_Calendar | Continuous calendar for time intelligence |
| stg_RetailTransactions | Staging data for transformation |

### Conceptual Model

```mermaid
flowchart TD
    P["DimProduct"] --> F["FactSales"]
    C["DimCustomer"] --> F
    G["DimGeography"] --> F
    D["DimDate_Calendar"] --> F
```

The model uses dimension-to-fact relationships to support filtering and analysis across products, customers, countries, and dates.

## 📊 Power BI Dashboard

The report contains six analytical pages.

### 01 — Executive Overview

High-level business performance through revenue, orders, customers, average order value, and units sold, with supporting sales and product visuals.

![Executive Overview](screenshots/01-executive-overview.png)

### 02 — Sales Performance

Time-based sales analysis, monthly revenue trends, quarterly performance, daily trends, and growth indicators.

![Sales Performance](screenshots/02-sales-performance.png)

### 03 — Product Analytics

Product-level revenue, sales volume, product contribution, and product performance comparisons.

![Product Analytics](screenshots/03-product-analytics.png)

### 04 — Customer Analytics

Customer purchasing behavior, repeat versus one-time customers, customer value, and purchase frequency.

![Customer Analytics](screenshots/04-customer-analytics.png)

### 05 — Geographic Analysis

Country-level revenue, customer distribution, order performance, and geographic comparisons.

![Geographic Analysis](screenshots/05-geographic-analysis.png)

### 06 — Revenue Intelligence

Revenue contribution, country revenue distribution, average selling price, revenue per order, and monthly revenue trends.

![Revenue Intelligence](screenshots/06-revenue-intelligence.png)

## 🧮 DAX & Business KPIs

The project uses DAX measures to calculate business performance indicators.

Examples include:

| KPI | Analytical Purpose |
|---|---|
| Total Revenue | Eligible sales revenue |
| Total Orders | Distinct invoices containing eligible sales |
| Total Customers | Distinct identified analytical customers |
| Average Order Value | Revenue divided by eligible orders |
| Units Sold | Eligible units sold |
| Previous Month Revenue | Revenue in the previous month |
| MoM Revenue Growth % | Month-over-month revenue change |
| Revenue YTD | Year-to-date revenue |
| YoY Revenue Growth % | Year-over-year revenue change |
| Repeat Customer Rate | Share of identified customers with multiple eligible orders |
| Average Selling Price | Revenue per unit sold |
| Revenue per Customer | Revenue divided by identified customers |

These measures support interactive reporting and time-based analysis.

## 💡 Business Questions Answered

This project is designed to investigate questions such as:

1. How is the business performing in terms of revenue and orders?
2. Which months and quarters generate the most revenue?
3. Which products contribute most to overall revenue?
4. Which products have the highest sales volume?
5. How many customers make repeat purchases?
6. Which customers contribute the most revenue?
7. Which countries generate the highest revenue?
8. How does revenue per order change over time?
9. How is revenue distributed across products and countries?

## ⚠️ Analytical Limitations

- The dataset does not provide reliable product cost information; therefore, profit, gross margin, and cost-based profitability are not calculated.
- Revenue represents eligible positive-quantity sales and excludes cancelled invoices, return transactions, and invalid price records according to the project's business rules.
- Gross transaction value can include negative adjustments and should not be interpreted as profit or net revenue.
- Customer ID `15287` is classified as an unknown analytical customer based on an unverified assumption.
- The source dataset covers a limited historical period, so year-over-year comparisons should be interpreted carefully.

## 📁 Project Structure

```text
enterprise-retail-sales-intelligence/
│
├── data/
│   ├── raw/
│   │   └── Online Retail.csv
│   ├── processed/
│   │   ├── retail_transactions_clean.csv
│   │   └── cleaning_audit.json
│   └── README.md
│
├── documentation/
│   ├── inspect_dataset.py
│   ├── data_quality_audit.py
│   ├── investigate_exceptions.py
│   ├── investigate_customer_id.py
│   ├── clean_data.py
│   └── data_quality_audit.md
│
├── powerbi/
│   └── Enterprise_Retail_Intelligence.pbix
│
├── screenshots/
│   ├── 01-executive-overview.png
│   ├── 02-sales-performance.png
│   ├── 03-product-analytics.png
│   ├── 04-customer-analytics.png
│   ├── 05-geographic-analysis.png
│   └── 06-revenue-intelligence.png
│
├── .gitignore
└── README.md
```

**Note:** Raw and processed CSV files are excluded from GitHub to avoid committing large data files. Download the original dataset from Kaggle and place it in `data/raw/` before running the cleaning pipeline.

## 🚀 How to Reproduce the Project

### 1. Clone the repository

```bash
git clone https://github.com/Rauof-Qadir/enterprise-retail-sales-intelligence.git
cd enterprise-retail-sales-intelligence
```

### 2. Install Python dependencies

```bash
pip install pandas numpy openpyxl
```

### 3. Download the dataset

Download the [Kaggle dataset](https://www.kaggle.com/datasets/abhishekrp1517/online-retail-transactions-dataset) and place `Online Retail.csv` inside:

```text
data/raw/
```

### 4. Run the data inspection and audit

```bash
python documentation/inspect_dataset.py
python documentation/data_quality_audit.py
python documentation/investigate_exceptions.py
python documentation/investigate_customer_id.py
```

### 5. Run the cleaning pipeline

```bash
python documentation/clean_data.py
```

### 6. Open the Power BI report

Open:

```text
powerbi/Enterprise_Retail_Intelligence.pbix
```

Refresh the data source if necessary and review the report pages.

## 🎓 Skills Demonstrated

- Exploratory Data Analysis (EDA)
- Data Quality Assessment
- Data Cleaning & Preprocessing
- Business Rule Definition
- Data Transformation
- Dimensional Data Modeling
- DAX Measures & Time Intelligence
- KPI Development
- Interactive Business Intelligence
- Data Visualization
- Business Performance Analysis
- Git & GitHub Documentation

## 👨‍💻 Author

**Rauof Qadir**

Software Engineering Graduate | Aspiring Data Scientist & Data Analyst

Interested in Data Science, Business Intelligence, Machine Learning, and building data-driven solutions.

- GitHub: [@Rauof-Qadir](https://github.com/Rauof-Qadir)

---

<p align="center">
  <strong>Turning Retail Data into Business Intelligence.</strong><br/>
  Built as an end-to-end portfolio project.
</p>