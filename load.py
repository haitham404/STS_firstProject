"""Load stage: Write clean DataFrame to CSV and prepare for PostgreSQL."""

import pandas as pd


def save_clean_data(df: pd.DataFrame, csv_path: str = "clean_real_estate.csv") -> None:
    """Save the cleaned DataFrame to CSV.

    The raw dataset remains unchanged; this writes only the transformed copy.

    Args:
        df: Cleaned DataFrame from the transform stage.
        csv_path: Output path (default: data/processed/clean_real_estate.csv).
    """
    # Ensure output directory exists
    import os
    os.makedirs(os.path.dirname(csv_path), exist_ok=True)

    df.to_csv(csv_path, index=False)
    print(f"Clean dataset saved to {csv_path}")
    print(f"  Rows: {len(df)}, Columns: {len(df.columns)}")


def main():
    csv_input = "egypt_real_estate_listings.csv"
    csv_output = "data/processed/clean_real_estate.csv"

    from extract import extract_raw_data
    from transform import transform_data

    raw_df = extract_raw_data(csv_input)
    clean_df = transform_data(raw_df)
    save_clean_data(clean_df, csv_output)


if __name__ == "__main__":
    main()
