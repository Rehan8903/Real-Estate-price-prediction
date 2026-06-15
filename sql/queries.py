import sqlite3
import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.abspath(os.path.join(BASE_DIR, "../data/housing.db"))


def run_query(query: str) -> pd.DataFrame:
    with sqlite3.connect(DB_PATH) as conn:
        return pd.read_sql_query(query, conn)


# 🧠 All business queries in one place
queries = {

    "Total Houses": """
        SELECT COUNT(*) AS total_houses
        FROM housing;
    """,

    "Average Price": """
        SELECT ROUND(AVG(Price), 2) AS average_price
        FROM housing;
    """,

    "Maximum Price": """
        SELECT ROUND(MAX(Price), 2) AS max_price
        FROM housing;
    """,

    "Minimum Price": """
        SELECT ROUND(MIN(Price), 2) AS min_price
        FROM housing;
    """,

    "Average Area Income": """
        SELECT ROUND(AVG([Avg. Area Income]), 2) AS avg_income
        FROM housing;
    """,

    "Average House Age": """
        SELECT ROUND(AVG([Avg. Area House Age]), 2) AS avg_house_age
        FROM housing;
    """,

    "Average Number of Rooms": """
        SELECT ROUND(AVG([Avg. Area Number of Rooms]), 2) AS avg_rooms
        FROM housing;
    """,

    "Average Number of Bedrooms": """
        SELECT ROUND(AVG([Avg. Area Number of Bedrooms]), 2) AS avg_bedrooms
        FROM housing;
    """,

    "Average Population": """
        SELECT ROUND(AVG([Area Population]), 2) AS avg_population
        FROM housing;
    """,

    "Top 10 Most Expensive Houses": """
        SELECT
            Price,
            [Avg. Area Income],
            [Avg. Area House Age],
            [Avg. Area Number of Rooms]
        FROM housing
        ORDER BY Price DESC
        LIMIT 10;
    """,

    "Top 10 Cheapest Houses": """
        SELECT
            Price,
            [Avg. Area Income],
            [Avg. Area House Age],
            [Avg. Area Number of Rooms]
        FROM housing
        ORDER BY Price ASC
        LIMIT 10;
    """
}


if __name__ == "__main__":

    for name, query in queries.items():
        print(f"\n\n===== {name} =====\n")
        result = run_query(query)
        print(result)