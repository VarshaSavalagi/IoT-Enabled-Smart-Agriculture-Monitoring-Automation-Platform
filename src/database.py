import sqlite3

DB_PATH = "data/farm.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def create_table():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS sensor_data (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        timestamp TEXT,

        node_id TEXT,

        temperature REAL,

        humidity REAL,

        soil_moisture REAL,

        light REAL,

        water_level REAL,

        pump_status TEXT,

        alerts TEXT
    )
    """)

    conn.commit()
    conn.close()


def insert_data(record):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO sensor_data(
        timestamp,
        node_id,
        temperature,
        humidity,
        soil_moisture,
        light,
        water_level,
        pump_status,
        alerts
    )
    VALUES(?,?,?,?,?,?,?,?,?)
    """,
    (
        record["timestamp"],
        record["node_id"],
        record["temperature"],
        record["humidity"],
        record["soil_moisture"],
        record["light"],
        record["water_level"],
        record["pump_status"],
        record["alerts"]
    ))

    conn.commit()
    conn.close()