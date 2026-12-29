import os

import pandas as pd
import pg8000.native
from dotenv import load_dotenv

from monthly_rainfall import build_daily_table, download_weather

load_dotenv()  # Read the database password from the .env file

LOCATION_NAME = "Lagos Island"


def connect():
    return pg8000.native.Connection(
        user="postgres",
        password=os.environ["DB_PASSWORD"],
        host="localhost",
        port=5432,
        database="environment",
    )


def to_number(value):
    # Databases store missing values as NULL, which Python calls None
    return None if pd.isna(value) else float(value)


def get_location_id(conn, name):
    rows = conn.run("SELECT id FROM locations WHERE name = :name", name=name)
    return rows[0][0]


def count_rows(conn, location_id):
    rows = conn.run(
        "SELECT COUNT(*) FROM daily_weather WHERE location_id = :id", id=location_id
    )
    return rows[0][0]


def load_daily_weather(conn, location_id, daily):
    for date, row in daily.iterrows():
        conn.run(
            """
            INSERT INTO daily_weather (location_id, date, rainfall_mm, temperature_c)
            VALUES (:location_id, :date, :rainfall, :temperature)
            ON CONFLICT (location_id, date) DO NOTHING
            """,
            location_id=location_id,
            date=date.date(),
            rainfall=to_number(row["rainfall_mm"]),
            temperature=to_number(row["temperature_c"]),
        )


if __name__ == "__main__":
    daily_table = build_daily_table(download_weather())
    conn = connect()
    location_id = get_location_id(conn, LOCATION_NAME)

    before = count_rows(conn, location_id)
    load_daily_weather(conn, location_id, daily_table)
    after = count_rows(conn, location_id)

    print(f"Added {after - before} new days. Total stored: {after}")
    conn.close()