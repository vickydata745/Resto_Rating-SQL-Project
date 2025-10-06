### Resto_Rating SQL Project
# Database: PostgreSQL
# Tables: restaurants, restaurant_cuisines, customers, cuisines, ratings, consumer_cuisine_preferences

# ------------------------------------------------------------------------------
# Problem 1
# Find all restaurants in 'Ciudad Victoria' city whose names start with 'Cafe'.
# Expected Output: restaurant_id, Name (sorted by Name in descending order)
# ------------------------------------------------------------------------------

%%sql
SELECT restaurant_id, name
FROM restaurants
WHERE city = 'Ciudad Victoria' AND name LIKE 'Cafe%'
ORDER BY name DESC;

# ------------------------------------------------------------------------------
# Problem 2
# Determine the average order value for each order containing quantity >= 2.
# Formula: average_order_value = total_revenue / total_unique_orders
# total_revenue = (quantity * list_price * (1-discount))
# Expected Output: order_id, average_order_value (rounded to 4 decimals)
# Sort by average_order_value DESC, then order_id ASC
# ------------------------------------------------------------------------------

%%sql
SELECT order_id,
       ROUND(SUM(quantity * list_price * (1 - discount)) / COUNT(DISTINCT order_id), 4) AS average_order_value
FROM ratings
WHERE quantity >= 2
GROUP BY order_id
ORDER BY average_order_value DESC, order_id ASC;

# ------------------------------------------------------------------------------
# Problem 3
# Find total number of customers who are 'Social Drinker' and 'Single'.
# Expected Output: social_single_customers
# ------------------------------------------------------------------------------

%%sql
SELECT COUNT(*) AS social_single_customers
FROM customers
WHERE drink_level = 'Social Drinker' AND marital_status = 'Single'
ORDER BY social_single_customers ASC;

# ------------------------------------------------------------------------------
# Problem 4
# Calculate total sales for products with list price between 500 and 2000.
# total_sales = (quantity * list_price * (1-discount))
# Expected Output: product_id, total_sales (sorted by total_sales DESC)
# ------------------------------------------------------------------------------

%%sql
SELECT product_id,
       SUM(quantity * list_price * (1 - discount)) AS total_sales
FROM ratings
WHERE list_price BETWEEN 500 AND 2000
GROUP BY product_id
ORDER BY total_sales DESC;

# ------------------------------------------------------------------------------
# Problem 5
# Identify customers whose drink_level starts with 'A' or 'S' and age between 20 and 30.
# Expected Output: consumer_id, Drink_level, age
# Sort by age DESC, then consumer_id ASC
# ------------------------------------------------------------------------------

%%sql
SELECT consumer_id, drink_level, age
FROM customers
WHERE (drink_level LIKE 'A%' OR drink_level LIKE 'S%')
  AND age BETWEEN 20 AND 30
ORDER BY age DESC, consumer_id ASC;

# ------------------------------------------------------------------------------
# Problem 6
# Count number of orders with order_id 1, 2, or 3, and calculate their total spending.
# total_spending = (quantity * list_price * (1-discount))
# Expected Output: order_id, Total_unique_orders, total_spending
# Sort by total_spending DESC, then order_id ASC
# ------------------------------------------------------------------------------

%%sql
SELECT order_id,
       COUNT(DISTINCT order_id) AS total_unique_orders,
       SUM(quantity * list_price * (1 - discount)) AS total_spending
FROM ratings
WHERE order_id IN (1, 2, 3)
GROUP BY order_id
ORDER BY total_spending DESC, order_id ASC;

# ------------------------------------------------------------------------------
# Problem 7
# List the price level with the highest number of restaurants.
# Expected Output: Price, Restaurant_count (sorted by Restaurant_count DESC)
# ------------------------------------------------------------------------------

%%sql
SELECT price, COUNT(*) AS restaurant_count
FROM restaurants
GROUP BY price
ORDER BY restaurant_count DESC;

# ------------------------------------------------------------------------------
# Problem 8
# Find names of restaurants in 'Tamaulipas' state that contain 'Church' and have price level 'Low'.
# Expected Output: Name (sorted by Name DESC)
# ------------------------------------------------------------------------------

%%sql
SELECT name
FROM restaurants
WHERE state = 'Tamaulipas' AND name ILIKE '%Church%' AND price = 'Low'
ORDER BY name DESC;
