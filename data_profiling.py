import pandas as pd


def inspect_data(df):


    print("Shape:")
    print(df.shape)

    print("\nColumns:")
    print(df.columns.tolist())

    print("\nData Types:")
    print(df.dtypes)

    print("\nMissing Values:")
    print(df.isna().sum())

    print("\nDuplicate Rows:")
    print(df.duplicated().sum())

    print("\nFirst 5 Rows:")
    print(df.head())




    # Price
    print("\nPrice:")
    print(df["price"].head(10))

    # Size
    print("\nSize:")
    print(df["size"].head(10))

    # Bedrooms
    print("\nBedrooms:")
    print(df["bedrooms"].value_counts())

    # Bathrooms
    print("\nBathrooms:")
    print(df["bathrooms"].value_counts())

    # Type
    print("\nProperty Type:")
    print(df["type"].value_counts())

    # Payment method
    print("\nPayment Method:")
    print(df["payment_method"].value_counts())

    # Available from
    print("\nAvailable From:")
    print(df["available_from"].value_counts().head(20))


    print("for transform")

    print("""
    1. Price contains commas and is stored as text
       Example: 8,000,000

    2. Size contains both sqft and sqm
       Example: 732 sqft / 68 sqm

    3. Bedrooms contains different formats
       Examples:
       4
       1+ Maid
       studio
       7++ Maid

    4. Bathrooms contains some non-numeric values
       Examples:
       3
       7+
       none

    5. Down payment contains EGP and commas
       Example:
       1,200,000 EGP

    6. Available_from is stored as text
       Example:
       31 Aug 2025

    7. Text columns may need normalization
       type
       payment_method
       location
    """)


def main():

    csv_path = "egypt_real_estate_listings.csv"

    df = pd.read_csv(csv_path)

    inspect_data(df)


if __name__ == "__main__":
    main()
