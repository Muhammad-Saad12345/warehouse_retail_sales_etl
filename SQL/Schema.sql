CREATE TABLE dim_date (
    date_id INT IDENTITY PRIMARY KEY,
    full_date DATE UNIQUE,
    year INT,
    month INT
);


CREATE TABLE dim_supplier (
    supplier_id INT IDENTITY(1,1) PRIMARY KEY,
    supplier_name NVARCHAR(255) NOT NULL UNIQUE
);


CREATE TABLE dim_item (
    item_id INT IDENTITY PRIMARY KEY,
    item_code INT,
    item_description VARCHAR(255),
    item_type VARCHAR(50),
    UNIQUE (item_code, item_description)
);

CREATE TABLE fact_sales (
    sales_id INT IDENTITY PRIMARY KEY,

    date_id INT,
    supplier_id INT,
    item_id INT,

    retail_sales FLOAT,
    retail_transfers FLOAT,
    warehouse_sales FLOAT,
    total_sales FLOAT,

    FOREIGN KEY (date_id) REFERENCES dim_date(date_id),
    FOREIGN KEY (supplier_id) REFERENCES dim_supplier(supplier_id),
    FOREIGN KEY (item_id) REFERENCES dim_item(item_id)
);


----------------------------------------------------------------

select TOP 10 * from fact_sales;

----------------------------------------------------------------

SELECT 
    d.year,
    d.month,
    i.item_type,
    SUM(f.total_sales) AS total_sales
FROM fact_sales f
JOIN dim_date d ON f.date_id = d.date_id
JOIN dim_item i ON f.item_id = i.item_id
GROUP BY d.year, d.month, i.item_type
ORDER BY total_sales DESC;
