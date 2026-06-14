import sqlite3
import pandas as pd

DB_PATH = "data/farm.db"


def load_data():

    conn = sqlite3.connect(DB_PATH)

    query = """
    SELECT * FROM sensor_data
    """

    df = pd.read_sql(query, conn)

    conn.close()

    return df


def generate_metrics():

    df = load_data()

    if df.empty:
        return None

    metrics = {

        "total_records": len(df),

        "avg_temperature":
            round(df["temperature"].mean(), 2),

        "avg_humidity":
            round(df["humidity"].mean(), 2),

        "avg_soil":
            round(df["soil_moisture"].mean(), 2),

        "pump_on_count":
            len(df[df["pump_status"] == "ON"]),

        "alert_count":
            len(df[df["alerts"] != ""])
    }

    return metrics