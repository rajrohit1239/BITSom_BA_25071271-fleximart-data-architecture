-- dim_date (sample – January & February 2024)
INSERT INTO dim_date VALUES
(20240101,'2024-01-01','Monday',1,1,'January','Q1',2024,FALSE),
(20240106,'2024-01-06','Saturday',6,1,'January','Q1',2024,TRUE),
(20240115,'2024-01-15','Monday',15,1,'January','Q1',2024,FALSE),
(20240203,'2024-02-03','Saturday',3,2,'February','Q1',2024,TRUE),
(20240218,'2024-02-18','Sunday',18,2,'February','Q1',2024,TRUE);

-- dim_product
INSERT INTO dim_product (product_id, product_name, category, subcategory, unit_price) VALUES
('P001','Laptop Pro','Electronics','Laptops',50000),
('P002','Smartphone X','Electronics','Phones',30000),
('P003','Headphones','Electronics','Audio',8000),
('P004','Running Shoes','Fashion','Footwear',6000),
('P005','Jeans','Fashion','Clothing',3000);

-- dim_customer
INSERT INTO dim_customer (customer_id, customer_name, city, state, customer_segment) VALUES
('C001','John Doe','Mumbai','MH','Retail'),
('C002','Anita Sharma','Delhi','DL','Retail'),
('C003','Rahul Verma','Bangalore','KA','Corporate'),
('C004','Sneha Iyer','Chennai','TN','Retail');

-- fact_sales
INSERT INTO fact_sales (date_key, product_key, customer_key, quantity_sold, unit_price, discount_amount, total_amount) VALUES
(20240101,1,1,2,50000,0,100000),
(20240106,2,2,1,30000,2000,28000),
(20240115,3,3,3,8000,0,24000),
(20240203,4,4,2,6000,500,11500),
(20240218,5,1,4,3000,0,12000);
