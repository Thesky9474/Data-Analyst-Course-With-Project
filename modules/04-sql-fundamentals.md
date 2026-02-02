# Module 4: SQL Fundamentals

## 🎯 Learning Objectives

By the end of this module, you will be able to:
- Understand database concepts and structure
- Write basic to intermediate SQL queries
- Use aggregate functions and grouping
- Perform table joins for complex data retrieval
- Apply subqueries and CTEs

---

## 📚 Lesson 4.1: Database Fundamentals

### What is a Database?
A **database** is an organized collection of structured data stored electronically.

### Relational Database Management Systems (RDBMS)
- **MySQL** - Open-source, widely used
- **PostgreSQL** - Advanced features, open-source
- **SQL Server** - Microsoft's enterprise solution
- **SQLite** - Lightweight, file-based
- **Oracle** - Enterprise-grade

### Key Concepts

| Term | Definition |
|------|------------|
| **Table** | A collection of related data organized in rows and columns |
| **Row (Record)** | A single entry in a table |
| **Column (Field)** | A specific attribute of the data |
| **Primary Key** | Unique identifier for each row |
| **Foreign Key** | Links one table to another |
| **Schema** | Structure/blueprint of the database |

### Sample Database ERD

```
┌─────────────────┐       ┌─────────────────┐
│    CUSTOMERS    │       │     ORDERS      │
├─────────────────┤       ├─────────────────┤
│ customer_id PK  │───┐   │ order_id PK     │
│ first_name      │   │   │ customer_id FK  │←──┐
│ last_name       │   └──→│ order_date      │   │
│ email           │       │ total_amount    │   │
│ city            │       └─────────────────┘   │
└─────────────────┘                             │
                          ┌─────────────────┐   │
                          │  ORDER_ITEMS    │   │
                          ├─────────────────┤   │
                          │ item_id PK      │   │
                          │ order_id FK     │───┘
                          │ product_id FK   │
                          │ quantity        │
                          │ price           │
                          └─────────────────┘
```

---

## 📚 Lesson 4.2: Basic SQL Queries

### SELECT Statement

```sql
-- Select all columns
SELECT * FROM customers;

-- Select specific columns
SELECT first_name, last_name, email 
FROM customers;

-- Alias columns
SELECT first_name AS "First Name", 
       last_name AS "Last Name" 
FROM customers;
```

### WHERE Clause - Filtering Data

```sql
-- Basic comparison
SELECT * FROM orders 
WHERE total_amount > 100;

-- Multiple conditions with AND
SELECT * FROM customers 
WHERE city = 'New York' AND status = 'Active';

-- Multiple conditions with OR
SELECT * FROM products 
WHERE category = 'Electronics' OR category = 'Gadgets';

-- IN operator
SELECT * FROM customers 
WHERE city IN ('New York', 'Los Angeles', 'Chicago');

-- BETWEEN operator
SELECT * FROM orders 
WHERE order_date BETWEEN '2024-01-01' AND '2024-12-31';

-- LIKE for pattern matching
SELECT * FROM customers 
WHERE email LIKE '%@gmail.com';  -- Ends with @gmail.com

SELECT * FROM products 
WHERE name LIKE 'iPhone%';  -- Starts with iPhone

-- NULL handling
SELECT * FROM customers 
WHERE phone IS NULL;

SELECT * FROM customers 
WHERE phone IS NOT NULL;
```

### ORDER BY - Sorting Results

```sql
-- Ascending order (default)
SELECT * FROM products 
ORDER BY price;

-- Descending order
SELECT * FROM products 
ORDER BY price DESC;

-- Multiple columns
SELECT * FROM customers 
ORDER BY city ASC, last_name ASC;
```

### LIMIT - Restricting Results

```sql
-- Get top 10 results
SELECT * FROM products 
ORDER BY price DESC 
LIMIT 10;

-- Pagination (skip first 20, get next 10)
SELECT * FROM products 
ORDER BY price 
LIMIT 10 OFFSET 20;
```

### DISTINCT - Unique Values

```sql
-- Get unique cities
SELECT DISTINCT city FROM customers;

-- Count unique values
SELECT COUNT(DISTINCT city) FROM customers;
```

---

## 📚 Lesson 4.3: Aggregate Functions

### Common Aggregate Functions

| Function | Purpose | Example |
|----------|---------|---------|
| `COUNT()` | Count rows | `COUNT(*)` |
| `SUM()` | Sum values | `SUM(quantity)` |
| `AVG()` | Average value | `AVG(price)` |
| `MIN()` | Minimum value | `MIN(order_date)` |
| `MAX()` | Maximum value | `MAX(total_amount)` |

### Examples

```sql
-- Count all orders
SELECT COUNT(*) AS total_orders FROM orders;

-- Sum of all sales
SELECT SUM(total_amount) AS total_revenue FROM orders;

-- Average order value
SELECT AVG(total_amount) AS avg_order_value FROM orders;

-- Find price range
SELECT MIN(price) AS lowest_price, 
       MAX(price) AS highest_price 
FROM products;
```

### GROUP BY - Aggregating Groups

```sql
-- Sales by city
SELECT city, SUM(total_amount) AS total_sales
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
GROUP BY city;

-- Orders per customer
SELECT customer_id, COUNT(*) AS order_count
FROM orders
GROUP BY customer_id;

-- Monthly sales
SELECT 
    YEAR(order_date) AS year,
    MONTH(order_date) AS month,
    SUM(total_amount) AS monthly_sales
FROM orders
GROUP BY YEAR(order_date), MONTH(order_date)
ORDER BY year, month;
```

### HAVING - Filtering Groups

```sql
-- Customers with more than 5 orders
SELECT customer_id, COUNT(*) AS order_count
FROM orders
GROUP BY customer_id
HAVING COUNT(*) > 5;

-- Cities with sales over $10,000
SELECT city, SUM(total_amount) AS total_sales
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
GROUP BY city
HAVING SUM(total_amount) > 10000;
```

---

## 📚 Lesson 4.4: JOINs

### Types of JOINs

```
INNER JOIN          LEFT JOIN           RIGHT JOIN          FULL JOIN
   ┌───┐               ┌───┐               ┌───┐              ┌───┐
 ┌─┤ ∩ ├─┐           ██│ ∩ ├─┐           ┌─┤ ∩ │██          ██│ ∩ │██
 │ └───┘ │           ██└───┘ │           │ └───┘██          ██└───┘██
 │       │             │     │           │     │              │     │
 A   B   C           A   B   C           A   B   C          A   B   C
```

### INNER JOIN
Returns only matching rows from both tables.

```sql
SELECT 
    c.first_name,
    c.last_name,
    o.order_id,
    o.order_date,
    o.total_amount
FROM customers c
INNER JOIN orders o ON c.customer_id = o.customer_id;
```

### LEFT JOIN
Returns all rows from left table, matching rows from right.

```sql
-- All customers, with orders if they exist
SELECT 
    c.first_name,
    c.last_name,
    o.order_id,
    o.total_amount
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id;

-- Find customers who never ordered
SELECT 
    c.first_name,
    c.last_name
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
WHERE o.order_id IS NULL;
```

### RIGHT JOIN
Returns all rows from right table, matching rows from left.

```sql
SELECT 
    c.first_name,
    o.order_id,
    o.total_amount
FROM customers c
RIGHT JOIN orders o ON c.customer_id = o.customer_id;
```

### FULL OUTER JOIN
Returns all rows from both tables.

```sql
SELECT 
    c.first_name,
    o.order_id
FROM customers c
FULL OUTER JOIN orders o ON c.customer_id = o.customer_id;
```

### Multiple JOINs

```sql
SELECT 
    c.first_name,
    c.last_name,
    o.order_id,
    p.product_name,
    oi.quantity,
    oi.price
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
JOIN products p ON oi.product_id = p.product_id
WHERE o.order_date >= '2024-01-01';
```

---

## 📚 Lesson 4.5: Subqueries

### Subquery in WHERE Clause

```sql
-- Find customers who made orders above average
SELECT * FROM customers
WHERE customer_id IN (
    SELECT customer_id FROM orders
    WHERE total_amount > (SELECT AVG(total_amount) FROM orders)
);

-- Products that have never been ordered
SELECT * FROM products
WHERE product_id NOT IN (
    SELECT DISTINCT product_id FROM order_items
);
```

### Subquery in SELECT (Scalar Subquery)

```sql
SELECT 
    first_name,
    last_name,
    (SELECT COUNT(*) FROM orders o WHERE o.customer_id = c.customer_id) AS order_count
FROM customers c;
```

### Subquery in FROM (Derived Table)

```sql
SELECT 
    category,
    AVG(total_sales) AS avg_category_sales
FROM (
    SELECT 
        p.category,
        SUM(oi.quantity * oi.price) AS total_sales
    FROM products p
    JOIN order_items oi ON p.product_id = oi.product_id
    GROUP BY p.product_id, p.category
) AS product_sales
GROUP BY category;
```

---

## 📚 Lesson 4.6: Common Table Expressions (CTEs)

CTEs make complex queries more readable and reusable.

```sql
-- Basic CTE
WITH high_value_orders AS (
    SELECT 
        customer_id,
        COUNT(*) AS order_count,
        SUM(total_amount) AS total_spent
    FROM orders
    GROUP BY customer_id
    HAVING SUM(total_amount) > 1000
)
SELECT 
    c.first_name,
    c.last_name,
    h.order_count,
    h.total_spent
FROM customers c
JOIN high_value_orders h ON c.customer_id = h.customer_id;
```

### Multiple CTEs

```sql
WITH 
monthly_sales AS (
    SELECT 
        DATE_FORMAT(order_date, '%Y-%m') AS month,
        SUM(total_amount) AS sales
    FROM orders
    GROUP BY DATE_FORMAT(order_date, '%Y-%m')
),
sales_growth AS (
    SELECT 
        month,
        sales,
        LAG(sales) OVER (ORDER BY month) AS prev_month_sales
    FROM monthly_sales
)
SELECT 
    month,
    sales,
    prev_month_sales,
    ROUND((sales - prev_month_sales) / prev_month_sales * 100, 2) AS growth_percent
FROM sales_growth
WHERE prev_month_sales IS NOT NULL;
```

---

## 📚 Lesson 4.7: Window Functions

### ROW_NUMBER, RANK, DENSE_RANK

```sql
-- Rank products by price within each category
SELECT 
    product_name,
    category,
    price,
    ROW_NUMBER() OVER (PARTITION BY category ORDER BY price DESC) AS row_num,
    RANK() OVER (PARTITION BY category ORDER BY price DESC) AS rank_num,
    DENSE_RANK() OVER (PARTITION BY category ORDER BY price DESC) AS dense_rank_num
FROM products;
```

### Running Totals

```sql
-- Running total of sales by date
SELECT 
    order_date,
    total_amount,
    SUM(total_amount) OVER (ORDER BY order_date) AS running_total
FROM orders;
```

### Moving Averages

```sql
-- 7-day moving average
SELECT 
    order_date,
    total_amount,
    AVG(total_amount) OVER (
        ORDER BY order_date 
        ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
    ) AS moving_avg_7day
FROM orders;
```

---

## 🎯 Module 4 Project: E-commerce Database Analysis

### Database: Online Electronics Store

### Tasks:

1. **Basic Analysis**
   - List all products priced over $500
   - Find customers from California
   - Show the 10 most recent orders

2. **Aggregate Analysis**
   - Calculate total revenue by category
   - Find average order value by month
   - Identify top 5 customers by spending

3. **Join Analysis**
   - Create a report showing customer name, order details, and products
   - Find products that have never been ordered
   - List customers and their total number of orders

4. **Advanced Analysis**
   - Calculate month-over-month sales growth
   - Rank customers by total spending
   - Find the running total of daily sales

---

## 📖 Practice Resources

### Online SQL Practice
- [SQLZoo](https://sqlzoo.net/)
- [HackerRank SQL](https://www.hackerrank.com/domains/sql)
- [LeetCode Database](https://leetcode.com/problemset/database/)
- [Mode Analytics SQL Tutorial](https://mode.com/sql-tutorial/)

### Sample Databases
- [MySQL Sample Database (Employees)](https://dev.mysql.com/doc/employee/en/)
- [PostgreSQL Sample Database (DVD Rental)](https://www.postgresqltutorial.com/postgresql-sample-database/)

---

## ➡️ Next Module
**Module 5: Advanced SQL** - Take your SQL skills to the next level with optimization, stored procedures, and complex queries.
