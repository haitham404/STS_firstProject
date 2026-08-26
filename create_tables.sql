-- Star Schema DML: Table creation for real estate data warehouse

-- Dimension: Properties
CREATE TABLE dim_property (
    property_id SERIAL PRIMARY KEY,
    property_type VARCHAR(50) NOT NULL,
    UNIQUE (property_type)
);

-- Dimension: Locations
CREATE TABLE dim_location (
    location_id SERIAL PRIMARY KEY,
    location VARCHAR(500) NOT NULL UNIQUE
);

-- Dimension: Dates
CREATE TABLE dim_date (
    date_id SERIAL PRIMARY KEY,
    full_date DATE UNIQUE NOT NULL,
    year INTEGER NOT NULL,
    month INTEGER NOT NULL,
    day INTEGER NOT NULL,
    day_of_week VARCHAR(10),
    is_weekend BOOLEAN DEFAULT FALSE
);

-- Dimension: Payment methods
CREATE TABLE dim_payment (
    payment_id SERIAL PRIMARY KEY,
    payment_method VARCHAR(50) NOT NULL UNIQUE
);

-- Fact table: Listings
CREATE TABLE fact_listings (
    listing_id SERIAL PRIMARY KEY,
    property_id INTEGER REFERENCES dim_property(property_id),
    location_id INTEGER REFERENCES dim_location(location_id),
    date_id INTEGER REFERENCES dim_date(date_id),
    payment_id INTEGER REFERENCES dim_payment(payment_id),

    price DECIMAL(15, 2),
    down_payment DECIMAL(15, 2),
    size_sqm DECIMAL(10, 2),
    bedrooms INTEGER,
    bathrooms DECIMAL(5, 2),

    created_at TIMESTAMP DEFAULT NOW()
);
