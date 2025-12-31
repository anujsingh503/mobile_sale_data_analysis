--1. How do total units sold by Brand?

SELECT 
    brand,
    SUM(units_sold) AS total_units_sold
FROM mobile_data
GROUP BY brand
ORDER BY total_units_sold DESC;

--2. Which Mobile Models generate the highest revenue?

SELECT 
    mobile_model,
    SUM(total_sale) AS total_revenue
FROM mobile_data
GROUP BY mobile_model
ORDER BY total_revenue DESC;

--3. What is the monthly and yearly sales trend?

SELECT 
    year,
    SUM(total_sale) AS yearly_sales
FROM mobile_data
GROUP BY year
ORDER BY year;

--4. On which day of the week are mobile sales highest?

SELECT 
    day_name,
    SUM(total_sale) AS total_sales
FROM mobile_data
GROUP BY day_name
ORDER BY total_sales DESC;

--5. Which city has the highest mobile sales?

SELECT 
    city,
    SUM(total_sale) AS total_sales
FROM mobile_data
GROUP BY city
ORDER BY total_sales DESC;

--6. How does average revenue per transaction vary by city?

SELECT 
    city,
    ROUND(AVG(total_sale), 2) AS avg_revenue_per_transaction
FROM mobile_data
GROUP BY city
ORDER BY avg_revenue_per_transaction DESC;

--7. Which payment method is most commonly used?

SELECT 
    payment_method,
    COUNT(*) AS usage_count
FROM mobile_data
GROUP BY payment_method
ORDER BY usage_count DESC;

--8. Which brands receive the highest customer ratings?

SELECT 
    brand,
    ROUND(AVG(customer_ratings), 2) AS avg_rating
FROM mobile_data
GROUP BY brand
ORDER BY avg_rating DESC;

--9. Do certain mobile models consistently receive higher ratings?

SELECT 
    mobile_model,
    ROUND(AVG(customer_ratings), 2) AS avg_rating,
    COUNT(*) AS rating_count
FROM mobile_data
GROUP BY mobile_model
HAVING COUNT(*) >= 5
ORDER BY avg_rating DESC;

--10. Are repeat customer names present in the dataset?

SELECT 
    customer_name,
    COUNT(*) AS purchase_count
FROM mobile_data
GROUP BY customer_name
HAVING COUNT(*) > 1
ORDER BY purchase_count DESC;
