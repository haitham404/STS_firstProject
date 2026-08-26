

import pandas as pd


def clean_price(df: pd.DataFrame, col: str = "price") -> pd.DataFrame:
    df[col] = (
        df[col]
        .astype("string")
        .str.replace(",", "", regex=False)
    )
    df[col] = pd.to_numeric(df[col], errors="coerce")
    invalid = df[col].isna().sum()



    return df


def clean_size(df: pd.DataFrame, col: str = "size") -> pd.DataFrame:
    size_str = df[col].astype("string")
    sqm = size_str.str.extract(
        r"([\d,]+)\s*sqm",
        expand=False
    )
    sqft = size_str.str.extract(
        r"([\d,]+)\s*sqft",
        expand=False
    )
    df["size_sqm"] = pd.to_numeric(
        sqm.str.replace(",", "", regex=False),
        errors="coerce"
    )
    df["size_sqft"] = pd.to_numeric(
        sqft.str.replace(",", "", regex=False),
        errors="coerce"
    )

    sqm_count = df["size_sqm"].notna().sum()
    sqft_count = df["size_sqft"].notna().sum()

    return df


def clean_bedrooms(df: pd.DataFrame,col: str = "bedrooms") -> pd.DataFrame:

    original = df[col].astype("string")
    extracted = original.str.extract(
        r"^(\d+)",
        expand=False
    )
    bedrooms = pd.to_numeric(
        extracted,
        errors="coerce"
    )
    is_studio = original.str.lower().eq("studio")
    bedrooms = bedrooms.where(
        ~is_studio,
        0
    )

    has_maid = original.str.contains(
        "maid",
        case=False,
        na=False
    )

    df["bedrooms"] = bedrooms.astype("Int64")
    df["has_maid"] = has_maid

    extracted_count = df["bedrooms"].notna().sum()
    maid_count = df["has_maid"].sum()


    return df


def clean_bathrooms(df: pd.DataFrame,col: str = "bathrooms") -> pd.DataFrame:
    df[col] = pd.to_numeric(
        df[col].astype("string"),
        errors="coerce"
    )
    converted = df[col].notna().sum()

    return df


def clean_down_payment(df: pd.DataFrame,col: str = "down_payment") -> pd.DataFrame:


    df[col] = (
        df[col]
        .astype("string")
        .str.replace("EGP", "", regex=False)
        .str.replace(",", "", regex=False)
        .str.strip()
    )

    df[col] = pd.to_numeric(
        df[col],
        errors="coerce"
    )

    invalid = df[col].isna().sum()


    return df


def clean_available_from(df: pd.DataFrame,col: str = "available_from") -> pd.DataFrame:
    df[col] = pd.to_datetime(
        df[col],
        format="%d %b %Y",
        errors="coerce"
    )

    converted = df[col].notna().sum()



    return df


def normalize_text(df: pd.DataFrame,cols: list = None) -> pd.DataFrame:



    if cols is None:
        cols = [
            "type",
            "payment_method",
            "location"
        ]

    for col in cols:

        if col in df.columns:

            df[col] = (
                df[col]
                .astype("string")
                .str.strip()
                .str.lower()
            )

    return df


def handle_invalid_values(df: pd.DataFrame) -> pd.DataFrame:

    # Price validation
    invalid_price = (
        df["price"].isna()
        | (df["price"] <= 0)
    ).sum()

    if invalid_price > 0:

        print(
            f"  [invalid] "
            f"{invalid_price} records have "
            f"invalid price"
        )

    # Size validation
    if "size_sqm" in df.columns:

        invalid_size = (
            df["size_sqm"].isna()
            | (df["size_sqm"] <= 0)
        ).sum()


    return df


def transform_data(df: pd.DataFrame) -> pd.DataFrame:

    original_count = len(df)

    print(
        f"Starting transform: "
        f"{original_count} rows\n"
    )

    # 1. Remove exact duplicates
    df = df.drop_duplicates()

    removed = (
        original_count
        - len(df)
    )

    print(
        f"1. Removed {removed} "
        f"exact duplicate listings"
    )

    print(
        f"   Rows remaining: {len(df)}"
    )

    # 2. Clean price
    df = clean_price(
        df,
        "price"
    )

    # 3. Clean size
    df = clean_size(
        df,
        "size"
    )

    # 4. Clean bedrooms
    df = clean_bedrooms(
        df,
        "bedrooms"
    )

    # 5. Clean bathrooms
    df = clean_bathrooms(
        df,
        "bathrooms"
    )

    # 6. Clean down payment
    df = clean_down_payment(
        df,
        "down_payment"
    )

    # 7. Convert date
    df = clean_available_from(
        df,
        "available_from"
    )

    # 8. Normalize text
    df = normalize_text(
        df,
        [
            "type",
            "payment_method",
            "location"
        ]
    )

    # 9. Validate invalid values
    df = handle_invalid_values(df)

    # 10. Flag unusable records
    has_price = df["price"].notna()
    has_size = df["size_sqm"].notna()

    usable = (
        has_price
        | has_size
    )

    usable_count = usable.sum()
    unusable_count = (~usable).sum()

    print(
        f"\n10. Usable records: "
        f"{usable_count}/{len(df)}"
    )

    if unusable_count > 0:

        print(
            f"    Flagged {unusable_count} "
            f"records with no price or size info"
        )

    print(
        f"\nTransform complete: "
        f"{len(df)} rows output"
    )

    return df
