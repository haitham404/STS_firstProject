import pandas as pd
import psycopg2


DB_CONFIG = {
    "dbname": "first_project",
    "user": "haytham",
}

CSV_PATH = "data/processed/clean_real_estate.csv"


def load_data():
    print(f"Reading: {CSV_PATH}")

    df = pd.read_csv(CSV_PATH)

    print(f"Rows: {len(df)}")
    print(f"Columns: {len(df.columns)}")


    conn = psycopg2.connect(**DB_CONFIG)
    cursor = conn.cursor()

    try:
        # --------------------------------------------------
        # 1. dim_property
        # --------------------------------------------------
        property_values = (
            df["type"]
            .dropna()
            .drop_duplicates()
            .tolist()
        )

        for property_type in property_values:
            cursor.execute(
                """
                INSERT INTO dim_property (property_type)
                VALUES (%s)
                ON CONFLICT (property_type) DO NOTHING
                """,
                (property_type,),
            )

        print(f"dim_property: {len(property_values)} values processed")


        # --------------------------------------------------
        # 2. dim_location
        # --------------------------------------------------
        location_values = (
            df["location"]
            .dropna()
            .drop_duplicates()
            .tolist()
        )

        for location in location_values:
            cursor.execute(
                """
                INSERT INTO dim_location (location)
                VALUES (%s)
                ON CONFLICT (location) DO NOTHING
                """,
                (location,),
            )

        print(f"dim_location: {len(location_values)} values processed")


        # --------------------------------------------------
        # 3. dim_payment
        # --------------------------------------------------
        payment_values = (
            df["payment_method"]
            .dropna()
            .drop_duplicates()
            .tolist()
        )

        for payment_method in payment_values:
            cursor.execute(
                """
                INSERT INTO dim_payment (payment_method)
                VALUES (%s)
                ON CONFLICT (payment_method) DO NOTHING
                """,
                (payment_method,),
            )

        print(f"dim_payment: {len(payment_values)} values processed")


        # --------------------------------------------------
        # 4. dim_date
        # --------------------------------------------------
        df["available_from"] = pd.to_datetime(
            df["available_from"],
            errors="coerce",
        )

        date_values = (
            df["available_from"]
            .dropna()
            .drop_duplicates()
            .sort_values()
        )

        for date_value in date_values:
            full_date = date_value.date()
            year = date_value.year
            month = date_value.month
            day = date_value.day
            day_of_week = date_value.strftime("%A")
            is_weekend = date_value.weekday() >= 5

            cursor.execute(
                """
                INSERT INTO dim_date (
                    full_date,
                    year,
                    month,
                    day,
                    day_of_week,
                    is_weekend
                )
                VALUES (%s, %s, %s, %s, %s, %s)
                ON CONFLICT (full_date) DO NOTHING
                """,
                (
                    full_date,
                    year,
                    month,
                    day,
                    day_of_week,
                    is_weekend,
                ),
            )

        print(f"dim_date: {len(date_values)} values processed")


        # --------------------------------------------------
        # Build lookup dictionaries
        # --------------------------------------------------

        cursor.execute(
            """
            SELECT property_id, property_type
            FROM dim_property
            """
        )

        property_map = {
            property_type: property_id
            for property_id, property_type in cursor.fetchall()
        }


        cursor.execute(
            """
            SELECT location_id, location
            FROM dim_location
            """
        )

        location_map = {
            location: location_id
            for location_id, location in cursor.fetchall()
        }


        cursor.execute(
            """
            SELECT payment_id, payment_method
            FROM dim_payment
            """
        )

        payment_map = {
            payment_method: payment_id
            for payment_id, payment_method in cursor.fetchall()
        }


        cursor.execute(
            """
            SELECT date_id, full_date
            FROM dim_date
            """
        )

        date_map = {
            full_date: date_id
            for date_id, full_date in cursor.fetchall()
        }


        # --------------------------------------------------
        # 5. fact_listings
        # --------------------------------------------------

        fact_rows = 0

        for _, row in df.iterrows():

            property_id = None
            if pd.notna(row["type"]):
                property_id = property_map.get(row["type"])


            location_id = None
            if pd.notna(row["location"]):
                location_id = location_map.get(row["location"])


            payment_id = None
            if pd.notna(row["payment_method"]):
                payment_id = payment_map.get(row["payment_method"])


            date_id = None
            if pd.notna(row["available_from"]):
                date_id = date_map.get(
                    row["available_from"].date()
                )


            price = (
                None
                if pd.isna(row["price"])
                else float(row["price"])
            )

            down_payment = (
                None
                if pd.isna(row["down_payment"])
                else float(row["down_payment"])
            )

            size_sqm = (
                None
                if pd.isna(row["size_sqm"])
                else float(row["size_sqm"])
            )

            bedrooms = (
                None
                if pd.isna(row["bedrooms"])
                else int(row["bedrooms"])
            )

            bathrooms = (
                None
                if pd.isna(row["bathrooms"])
                else float(row["bathrooms"])
            )


            cursor.execute(
                """
                INSERT INTO fact_listings (
                    property_id,
                    location_id,
                    date_id,
                    payment_id,
                    price,
                    down_payment,
                    size_sqm,
                    bedrooms,
                    bathrooms
                )
                VALUES (
                    %s, %s, %s, %s, %s,
                    %s, %s, %s, %s
                )
                """,
                (
                    property_id,
                    location_id,
                    date_id,
                    payment_id,
                    price,
                    down_payment,
                    size_sqm,
                    bedrooms,
                    bathrooms,
                ),
            )

            fact_rows += 1

        conn.commit()

        print("\nLoad completed successfully!")
        print(f"fact_listings: {fact_rows} rows inserted")


    except Exception as e:
        conn.rollback()
        print("\nERROR:")
        print(e)
        raise

    finally:
        cursor.close()
        conn.close()


if __name__ == "__main__":
    load_data()
