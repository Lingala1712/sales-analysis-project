-- Total Sales
SELECT SUM(Sales) AS total_sales
FROM orders;

-- Sales by Region
SELECT Region, SUM(Sales) AS total_sales
FROM orders
GROUP BY Region
ORDER BY total_sales DESC;

-- Top 10 Customers
SELECT "Customer Name", SUM(Sales) AS total_sales
FROM orders
GROUP BY "Customer Name"
ORDER BY total_sales DESC
LIMIT 10;

-- Monthly Sales
SELECT DATE_TRUNC('month', "Order Date") AS month,
       SUM(Sales) AS total_sales
FROM orders
GROUP BY month
ORDER BY month;

-- Top Products
SELECT "Product Name", SUM(Sales) AS total_sales
FROM orders
GROUP BY "Product Name"
ORDER BY total_sales DESC
LIMIT 10;
