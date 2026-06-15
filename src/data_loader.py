import pandas as pd


def load_data(path):
    """
    Load dataset from CSV file.
    """

    df = pd.read_csv(path)

    return df


if __name__ == "__main__":

    data = load_data("data/raw/housing.csv")

    print(data.head())

    print("\nShape:", data.shape)