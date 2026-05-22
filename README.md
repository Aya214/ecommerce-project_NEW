# 🛒 E-Commerce Data Engineering Pipeline

A complete beginner-friendly **Data Engineering Project** that simulates a real-world E-Commerce analytics workflow using:

- Python
- PostgreSQL
- Apache Airflow
- SQL
- Power BI

This project demonstrates the full lifecycle of Data Engineering from synthetic data generation to ETL automation, Data Warehouse modeling, and dashboard visualization.

---

# 📌 Project Overview

Modern businesses generate massive amounts of transactional data daily.  
This project simulates how companies collect, transform, store, and analyze E-Commerce data using a complete ETL pipeline.

The system includes:

- Synthetic data generation
- PostgreSQL database integration
- ETL pipeline implementation
- Star Schema Data Warehouse
- SQL analytics
- Apache Airflow orchestration
- Power BI dashboards

---

# 🏗️ System Architecture

```text
Python Scripts
      ↓
CSV Files
      ↓
PostgreSQL Database
      ↓
Data Warehouse (Star Schema)
      ↓
Power BI Dashboard
```

---

# 🚀 Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data generation & ETL |
| Faker | Synthetic data generation |
| Pandas | Data manipulation |
| PostgreSQL | Relational database |
| SQLAlchemy | Database connection |
| Apache Airflow | Workflow orchestration |
| SQL | Data transformation & analytics |
| Power BI | Dashboard visualization |
| DBeaver | Database management |
| VS Code | Development environment |

---

# 📂 Project Structure

```bash
ecommerce-data-engineering/
│
├── airflow/
│   └── dags/
│
├── dashboard/
│   └── ecommerce_dashboard.pbix
│
├── data/
│   ├── customers.csv
│   ├── products.csv
│   └── orders.csv
│
├── screenshots/
│
├── scripts/
│   ├── generate_data.py
│   ├── load_to_postgres.py
│   ├── transform_data.py
│   └── create_data_warehouse.py
│
├── sql/
│   ├── schema.sql
│   ├── transformations.sql
│   └── analytical_queries.sql
│
├── README.md
└── .gitignore
```

---

# 🔄 ETL Pipeline

The ETL workflow follows these steps:

1. Generate synthetic E-Commerce data using Python
2. Export data into CSV files
3. Load data into PostgreSQL
4. Transform raw data into analytical tables
5. Build a Star Schema Data Warehouse
6. Create SQL analytical queries
7. Visualize business insights using Power BI

---

# ⭐ Database Design

## Raw Schema

Stores original generated data.

### Raw Tables
- `raw.customers`
- `raw.products`
- `raw.orders`

---

# ⭐ Data Warehouse Design

The project implements a **Star Schema** design optimized for analytical reporting.

## Fact Table
### `fact_orders`

Contains:
- quantity
- total_amount
- order_date

## Dimension Tables

### `dim_customers`
Contains customer information.

### `dim_products`
Contains product information.

### `dim_date`
Contains:
- day
- month
- year

---

# ⚡ Apache Airflow Integration

Apache Airflow was used to automate and orchestrate the ETL workflow using DAGs (Directed Acyclic Graphs).

## DAG Workflow

```text
generate_data
      ↓
load_to_postgres
      ↓
transform_data
      ↓
create_data_warehouse
```

## Airflow Features Used

- DAG creation
- Task orchestration
- Workflow scheduling
- Dependency management
- ETL automation
- Monitoring and logging



# 📊 SQL Analytics

Several SQL analytical queries were developed to extract business insights.

## Example Queries

### Total Revenue

```sql
SELECT SUM(total_amount) AS total_sales
FROM dw.fact_orders;
```

### Top Selling Products

```sql
SELECT
    p.product_name,
    SUM(f.quantity) AS total_quantity
FROM dw.fact_orders f
JOIN dw.dim_products p
ON f.product_id = p.product_id
GROUP BY p.product_name
ORDER BY total_quantity DESC
LIMIT 10;
```

### Monthly Sales Trend

```sql
SELECT
    d.month,
    SUM(f.total_amount) AS monthly_sales
FROM dw.fact_orders f
JOIN dw.dim_date d
ON CAST(f.order_date AS DATE) = d.full_date
GROUP BY d.month
ORDER BY d.month;
```



# 📈 Power BI Dashboard

The Power BI dashboard provides interactive business insights and analytical reporting.

## Dashboard Features

- KPI Cards
- Total Sales Analysis
- Monthly Sales Trends
- Top Products Visualization
- Interactive Filtering



# 🧩 Challenges & Solutions

| Challenge | Solution |
|---|---|
| Date type mismatch | Used CAST() conversion |
| Power BI relationship issues | Created custom Month column |
| Incorrect dashboard aggregation | Applied monthly grouping |



# ✅ Results

The project successfully achieved:

- Automated ETL pipeline
- PostgreSQL integration
- Data Warehouse implementation
- SQL analytical reporting
- Apache Airflow automation
- Interactive Power BI dashboards

