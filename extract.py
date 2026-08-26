

import pandas as pd


def extract_raw_data(csv_path: str) -> pd.DataFrame:
    df = pd.read_csv(csv_path)
    return df


if __name__ == "__main__":
    csv_path = "egypt_real_estate_listings.csv"
    df = extract_raw_data(csv_path)
