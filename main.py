from datetime import datetime
import time
import os
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

from src.database import create_table, insert_data
from src.sensor_simulator import NODES, generate_sensor_data
from src.irrigation_logic import check_pump
from src.alerts import generate_alerts
from src.report_generator import generate_report

# ==========================================
# CONFIGURATION
# ==========================================

TOTAL_CYCLES = 20
DELAY_SECONDS = 10

# ==========================================
# CREATE FOLDERS
# ==========================================

os.makedirs("outputs/logs", exist_ok=True)
os.makedirs("outputs/reports", exist_ok=True)
os.makedirs("images", exist_ok=True)

# ==========================================
# DATABASE
# ==========================================

create_table()

print("\n" + "=" * 70)
print(" SMART AGRICULTURE MONITORING PLATFORM ")
print("=" * 70)

# ==========================================
# DATA COLLECTION
# ==========================================

for cycle in range(1, TOTAL_CYCLES + 1):

    print("\n" + "=" * 70)
    print(f"MONITORING CYCLE {cycle}/{TOTAL_CYCLES}")
    print("=" * 70)

    for node in NODES:

        data = generate_sensor_data(node)

        pump_status = check_pump(
            data["soil_moisture"]
        )

        alert_list = generate_alerts(data)

        record = {

            "timestamp":
                datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                ),

            "node_id":
                data["node_id"],

            "temperature":
                data["temperature"],

            "humidity":
                data["humidity"],

            "soil_moisture":
                data["soil_moisture"],

            "light":
                data["light"],

            "water_level":
                data["water_level"],

            "pump_status":
                pump_status,

            "alerts":
                ",".join(alert_list)
        }

        # Save to DB
        insert_data(record)

        # Terminal Output
        print(f"""
Node ID        : {record['node_id']}
Temperature    : {record['temperature']} °C
Humidity       : {record['humidity']} %
Soil Moisture  : {record['soil_moisture']} %
Light          : {record['light']} Lux
Water Level    : {record['water_level']} %
Pump Status    : {record['pump_status']}
Alerts         : {record['alerts']}
Timestamp      : {record['timestamp']}
        """)

    print(f"\nWaiting {DELAY_SECONDS} seconds...\n")

    time.sleep(DELAY_SECONDS)

# ==========================================
# LOAD DATA
# ==========================================

conn = sqlite3.connect("data/farm.db")

df = pd.read_sql(
    "SELECT * FROM sensor_data",
    conn
)

conn.close()

# ==========================================
# EXPORT CSV
# ==========================================

df.to_csv(
    "data/sensor_data.csv",
    index=False
)

print("CSV Export Complete")

# ==========================================
# REPORT GENERATION
# ==========================================

generate_report()

print("Report Generated")

# ==========================================
# IMAGE 1
# ==========================================

plt.figure(figsize=(10,5))

plt.plot(df["temperature"])

plt.title("Temperature Trend")

plt.xlabel("Reading")

plt.ylabel("Temperature °C")

plt.tight_layout()

plt.savefig(
    "images/temperature_trend.png"
)

plt.close()

# ==========================================
# IMAGE 2
# ==========================================

plt.figure(figsize=(10,5))

plt.plot(df["soil_moisture"])

plt.title("Soil Moisture Trend")

plt.xlabel("Reading")

plt.ylabel("Soil Moisture %")

plt.tight_layout()

plt.savefig(
    "images/soil_moisture_trend.png"
)

plt.close()

# ==========================================
# IMAGE 3
# ==========================================

plt.figure(figsize=(10,5))

plt.plot(df["humidity"])

plt.title("Humidity Trend")

plt.xlabel("Reading")

plt.ylabel("Humidity %")

plt.tight_layout()

plt.savefig(
    "images/humidity_trend.png"
)

plt.close()

# ==========================================
# IMAGE 4
# ==========================================

pump_counts = df["pump_status"].value_counts()

plt.figure(figsize=(6,6))

pump_counts.plot(
    kind="pie",
    autopct="%1.1f%%"
)

plt.title(
    "Pump Status Distribution"
)

plt.ylabel("")

plt.savefig(
    "images/pump_status_distribution.png"
)

plt.close()

# ==========================================
# IMAGE 5
# ==========================================

zone_avg = (
    df.groupby("node_id")
    ["temperature"]
    .mean()
)

plt.figure(figsize=(8,5))

zone_avg.plot(
    kind="bar"
)

plt.title(
    "Average Temperature By Zone"
)

plt.ylabel(
    "Temperature °C"
)

plt.tight_layout()

plt.savefig(
    "images/zone_comparison.png"
)

plt.close()

print("Images Generated")

# ==========================================
# LOGGING
# ==========================================

with open(
    "outputs/logs/system.log",
    "a"
) as file:

    file.write(
        f"{datetime.now()} - Simulation Completed\n"
    )

print("Log Updated")

print("\nPROJECT EXECUTION COMPLETED")