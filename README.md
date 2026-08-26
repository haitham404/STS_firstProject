# Summit Technology Solutions Internship - First Project

## Project Overview

A simple data engineering project that processes Egyptian real estate listings from PropertyFinder EG using an ETL pipeline.

The project follows three main steps:

**Extract → Transform → Load**

## What I Did

- **Extracted** raw real estate data from `egypt_real_estate_listings.csv`
- **Transformed** the data by cleaning prices, sizes, bedrooms, bathrooms, down payments, and dates
- Normalized text columns and handled missing values
- **Built a Star Schema** using 4 dimension tables and 1 fact table
- **Loaded** the cleaned data into PostgreSQL using Python
- **Analyzed** the data using SQL queries

The cleaned dataset contains **19,924 listings**.

## Star Schema

The database uses a Star Schema with 4 dimension tables and 1 fact table:

- `dim_property` - property types such as apartment, chalet, villa, duplex, etc.
- `dim_location` - full property locations
- `dim_payment` - payment methods such as cash and installments
- `dim_date` - availability dates
- `fact_listings` - contains the listing data and foreign keys connecting it to the dimension tables


## Data Loading

The cleaned data is saved in:

`data/processed/clean_real_estate.csv`

The `load_to_postgres.py` script:

1. Reads the cleaned CSV
2. Inserts unique values into the dimension tables
3. Skips NULL values when creating dimension records
4. Gets the IDs from the dimension tables
5. Uses these IDs as foreign keys in `fact_listings`
6. Keeps missing values as `NULL` when appropriate

## Data Analysis

The project includes 8 simple SQL queries in `analytics.sql`.

The queries analyze:

- Total number of listings
- Average property price
- Number of listings by property type
- Average price by property type
- Listings by payment method
- Average price by location
- Number of listings by year
- Average price by number of bedrooms
