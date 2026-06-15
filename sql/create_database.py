import pandas as pd
import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

csv_path = os.path.join(BASE_DIR, "../data/raw/housing.csv")
db_path = os.path.join(BASE_DIR, "../data/housing.db")

df = pd.read_csv(csv_path)

with sqlite3.connect(db_path) as conn:
    df.to_sql("housing", conn, if_exists="replace", index=False)

print("Data loaded successfully into SQL!")