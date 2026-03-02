# 📦 Warehouse Retail Sales ETL Pipeline

This project demonstrates a complete **End-to-End ETL (Extract, Transform, Load) Data Engineering Pipeline** built using Python and SQL Server.

The pipeline processes raw warehouse retail sales data and loads it into a **Star Schema Data Warehouse** for analytics.

This project simulates a real-world industry use case where transactional data is cleaned, standardized, and transformed into a reporting-ready structure.

---

## 🚀 Project Objective

The goal of this project is to:

- Build a structured ETL pipeline from raw CSV data
- Clean and standardize inconsistent business data
- Design and populate a dimensional data warehouse
- Enable analytics-ready fact and dimension tables

---

## 🧱 Tech Stack Used

| Tool        | Purpose                     |
|-------------|-----------------------------|
| Python      | ETL pipeline development    |
| Pandas      | Data transformation         |
| SQL Server  | Data warehouse storage      |
| PyODBC      | Database connection         |
| CSV Files   | Source data                 |

---

## 🗂️ Project Architecture

Raw Data → Transform → Star Schema → Analytics Ready Warehouse

---


---

## 🏗️ Data Warehouse Design

### Dimension Tables

#### 📅 dim_date

| Column     |
|------------|
| date_id    |
| full_date  |
| year       |
| month      |

---

#### 🏢 dim_supplier

| Column        |
|---------------|
| supplier_id   |
| supplier_name |

---

#### 📦 dim_item

| Column           |
|------------------|
| item_id          |
| item_code        |
| item_description |
| item_type        |

---

### 📊 Fact Table

#### fact_sales

| Column            |
|-------------------|
| date_id           |
| supplier_id       |
| item_id           |
| retail_sales      |
| retail_transfers  |
| warehouse_sales   |
| total_sales       |

---

## ⚙️ ETL Pipeline Flow

### 1️⃣ Extract

Raw CSV data is ingested from:


---

### 2️⃣ Transform

Data cleaning includes:

- Date formatting
- Null handling
- Numeric validation
- Type standardization
- Duplicate removal

Cleaned data is saved to:


---

### 3️⃣ Load

Data is loaded into SQL Server warehouse:

- Dimensions loaded first
- Fact table populated using surrogate keys
- Data validation applied before insert

---

## ▶️ How to Run the Pipeline

### Step 1 — Install Requirements


---

### 3️⃣ Load

Data is loaded into SQL Server warehouse:

- Dimensions loaded first
- Fact table populated using surrogate keys
- Data validation applied before insert

---

## ▶️ How to Run the Pipeline

### Step 1 — Install Requirements


---

### 3️⃣ Load

Data is loaded into SQL Server warehouse:

- Dimensions loaded first
- Fact table populated using surrogate keys
- Data validation applied before insert

---

## ▶️ How to Run the Pipeline

### Step 1 — Install Requirements

---

### Step 2 — Setup SQL Server

Run:


to create warehouse tables.

---

### Step 3 — Run ETL Pipeline

Execute in order:


---

## 📈 Business Use Case

This pipeline enables analysis such as:

- Supplier performance
- Product category trends
- Warehouse vs Retail demand
- Monthly sales movement

---

## 🧠 Real-World Relevance

This project mirrors industry practices where:

- Raw operational data is messy
- Business entities are normalized into dimensions
- Metrics are stored in fact tables
- Analytics is built on structured models

---

## 🔍 Key Data Engineering Concepts Applied

- ETL Pipeline Development
- Data Cleaning & Standardization
- Star Schema Modeling
- Surrogate Key Handling
- Fact-Dimension Relationships
- SQL + Python Integration

---

## 📊 Example Analytics Questions This Warehouse Can Answer

- Which suppliers generate the highest sales?
- Which item types move fastest?
- How does warehouse vs retail demand compare?
- Monthly sales trend analysis

---

## 📌 Future Improvements

- Add Airflow orchestration
- Add incremental loading
- Add data validation layer
- Add BI dashboard integration

---

## 🎯 Interview Talking Points

You can describe this project as:

> I built an end-to-end ETL pipeline that transforms raw retail warehouse data into a structured star schema for analytics using Python and SQL Server.

---

## 📬 Author

Muhammad Saad  
Data Engineer

