# FlexiMart Data Warehouse – Star Schema Design

## Section 1: Schema Overview

### FACT TABLE: fact_sales
- Grain: One row per product per order line item
- Business Process: Sales transactions

Measures:
- quantity_sold: Number of units sold
- unit_price: Price per unit at time of sale
- discount_amount: Discount applied on the sale
- total_amount: Final sale value (quantity × unit_price − discount)

Foreign Keys:
- date_key → dim_date
- product_key → dim_product
- customer_key → dim_customer

---

### DIMENSION TABLE: dim_date
Purpose: Supports time-based analysis and reporting  
Type: Conformed dimension

Attributes:
- date_key (PK): Surrogate key in YYYYMMDD format
- full_date: Actual calendar date
- day_of_week: Monday, Tuesday, etc.
- day_of_month: Numeric day
- month: Month number (1–12)
- month_name: January, February, etc.
- quarter: Q1, Q2, Q3, Q4
- year: Calendar year
- is_weekend: TRUE/FALSE

---

### DIMENSION TABLE: dim_product
Purpose: Stores product-related descriptive data

Attributes:
- product_key (PK): Surrogate key
- product_id: Business product code
- product_name: Name of product
- category: Electronics, Fashion, etc.
- subcategory: Smartphones, Clothing, etc.
- unit_price: Standard selling price

---

### DIMENSION TABLE: dim_customer
Purpose: Stores customer profile and segmentation data

Attributes:
- customer_key (PK): Surrogate key
- customer_id: Business customer ID
- customer_name: Full name of customer
- city: Customer city
- state: Customer state
- customer_segment: Retail, Corporate, etc.

---

## Section 2: Design Decisions

The fact table uses transaction-level granularity because it captures the most detailed sales data, allowing flexible analysis across products, customers, and time. This level supports accurate aggregations and detailed reporting without data loss.

Surrogate keys are used instead of natural keys to improve performance, ensure consistency, and handle changes in business keys without affecting historical data. They also simplify joins between fact and dimension tables.

This star schema design enables drill-down and roll-up operations efficiently. Analysts can roll up sales from daily to monthly or yearly levels using the date dimension, and drill down from category to individual product levels using the product dimension.

---

## Section 3: Sample Data Flow

Source Transaction:
Order #101, Customer "John Doe", Product "Laptop", Quantity: 2, Price: 50000

Data Warehouse Representation:

fact_sales:
- date_key: 20240115
- product_key: 5
- customer_key: 12
- quantity_sold: 2
- unit_price: 50000
- total_amount: 100000

dim_date:
- date_key: 20240115
- full_date: 2024-01-15
- month: 1
- quarter: Q1

dim_product:
- product_key: 5
- product_name: Laptop
- category: Electronics

dim_customer:
- customer_key: 12
- customer_name: John Doe
- city: Mumbai
