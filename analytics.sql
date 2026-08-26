-- 1. Count all listings
SELECT COUNT(*) AS total_listings
FROM fact_listings;


-- 2. Average property price
SELECT AVG(price) AS average_price
FROM fact_listings;


-- 3. Number of listings for each property type
SELECT
    p.property_type,
    COUNT(*) AS number_of_listings
FROM fact_listings f
JOIN dim_property p
    ON f.property_id = p.property_id
GROUP BY p.property_type
ORDER BY number_of_listings DESC;


-- 4. Average price for each property type
SELECT
    p.property_type,
    AVG(f.price) AS average_price
FROM fact_listings f
JOIN dim_property p
    ON f.property_id = p.property_id
GROUP BY p.property_type
ORDER BY average_price DESC;


-- 5. Number of listings for each payment method
SELECT
    p.payment_method,
    COUNT(*) AS number_of_listings
FROM fact_listings f
JOIN dim_payment p
    ON f.payment_id = p.payment_id
GROUP BY p.payment_method;


-- 6. Average price by location
SELECT
    l.location,
    AVG(f.price) AS average_price
FROM fact_listings f
JOIN dim_location l
    ON f.location_id = l.location_id
GROUP BY l.location
ORDER BY average_price DESC
LIMIT 10;


-- 7. Number of listings by year
SELECT
    d.year,
    COUNT(*) AS number_of_listings
FROM fact_listings f
JOIN dim_date d
    ON f.date_id = d.date_id
GROUP BY d.year
ORDER BY d.year;


-- 8. Average price by number of bedrooms
SELECT
    bedrooms,
    AVG(price) AS average_price
FROM fact_listings
WHERE bedrooms IS NOT NULL
GROUP BY bedrooms
ORDER BY bedrooms;
