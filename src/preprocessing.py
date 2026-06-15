import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "../data/raw/housing.csv")

def load_and_clean_data():

    df = pd.read_csv(DATA_PATH)

    # Drop non-usable feature (for now)
    if "Address" in df.columns:
        df = df.drop("Address", axis=1)

    return df


if __name__ == "__main__":
    df = load_and_clean_data()
    print(df.head())
    print(df.columns)