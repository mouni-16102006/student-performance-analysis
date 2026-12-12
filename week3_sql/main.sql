
-- ============================================
-- WEEK 3: BUSINESS DATA ANALYSIS USING SQL
-- Codomax Digital Solutions Internship
-- ============================================

-- 1. CREATE CUSTOMERS TABLE
-- --------------------------------------------

CREATE TABLE Customers (
    customer_id INT PRIMARY KEY,
    customer_name VARCHAR(100),
    city VARCHAR(50)
);

INSERT INTO Customers VALUES
(1,'Arun','Chennai'),
(2,'Priya','Coimbatore'),
(3,'Kumar','Madurai'),
(4,'Divya','Trichy'),
(5,'Ravi','Salem');


-- 2. CREATE PRODUCTS TABLE
-- --------------------------------------------

CREATE TABLE Products (
    product_id INT PRIMARY KEY,
    product_name VARCHAR(100),
    category VARCHAR(50),
    price DECIMAL(10,2)
);

INSERT INTO Products VALUES
(101,'Laptop','Electronics',45000),
(102,'Mouse','Accessories',500),
(103,'Keyboard','Electronics',1200),
(104,'Chair','Furniture',3500),
(105,'Notebook','Stationery',100);


-- 3. CREATE ORDERS TABLE
-- --------------------------------------------

CREATE TABLE Orders (
    order_id INT PRIMARY KEY,
    customer_id INT,
    order_date DATE,
    status VARCHAR(30)
);

INSERT INTO Orders VALUES
(201,1,'2026-11-01','Delivered'),
(202,2,'2026-11-03','Delivered'),
(203,3,'2026-11-05','Pending'),
(204,4,'2026-11-07','Delivered'),
(205,5,'2026-11-09','Cancelled');


-- 4. DISPLAY ALL CUSTOMERS
-- --------------------------------------------

SELECT * FROM Customers;


-- 5. DISPLAY ALL PRODUCTS
-- --------------------------------------------

SELECT * FROM Products;


-- 6. FILTER DELIVERED ORDERS
-- --------------------------------------------

SELECT * FROM Orders
WHERE status='Delivered';


-- 7. SORT PRODUCTS BY PRICE
-- --------------------------------------------

SELECT * FROM Products
ORDER BY price DESC;


-- 8. COUNT ORDERS BY STATUS
-- --------------------------------------------

SELECT status, COUNT(*) AS total_orders
FROM Orders
GROUP BY status;


-- 9. AVERAGE PRODUCT PRICE
-- --------------------------------------------

SELECT AVG(price) AS average_price
FROM Products;


-- 10. HIGHEST PRODUCT PRICE
-- --------------------------------------------

SELECT MAX(price) AS highest_price
FROM Products;


-- 11. CUSTOMER DETAILS USING JOIN
-- --------------------------------------------

SELECT Customers.customer_name,
       Orders.order_id,
       Orders.status
FROM Customers
JOIN Orders
ON Customers.customer_id=Orders.customer_id;


-- 12. COUNT CUSTOMERS BY CITY
-- --------------------------------------------

SELECT city, COUNT(*) AS total_customers
FROM Customers
GROUP BY city;


-- 13. PRODUCTS ABOVE 1000
-- --------------------------------------------

SELECT * FROM Products
WHERE price > 1000;


-- 14. TOTAL CUSTOMERS
-- --------------------------------------------

SELECT COUNT(*) AS total_customers
FROM Customers;


-- 15. LOWEST PRODUCT PRICE
-- --------------------------------------------

SELECT MIN(price) AS lowest_price
FROM Products;


-- ============================================
-- END OF WEEK 3 PROJECT
-- ============================================
