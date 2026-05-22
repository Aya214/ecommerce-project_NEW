DROP SCHEMA IF EXISTS dw CASCADE;

CREATE SCHEMA dw;

CREATE TABLE dw.dim_customers AS

SELECT DISTINCT

    customer_id,
    customer_name,
    email,
    city,
    country

FROM raw.customers;

CREATE TABLE dw.dim_products AS

SELECT DISTINCT

    product_id,
    product_name,
    category,
    price

FROM raw.products;

CREATE TABLE dw.dim_date AS

SELECT DISTINCT

    order_date AS full_date,

    EXTRACT(DAY FROM order_date) AS day,

    EXTRACT(MONTH FROM order_date) AS month,

    EXTRACT(YEAR FROM order_date) AS year

FROM raw.orders;

CREATE TABLE dw.fact_orders AS

SELECT

    order_id,
    customer_id,
    product_id,
    order_date,
    quantity,
    total_amount

FROM raw.orders;