# Implementation Details

## Technology Stack

### Programming Language

Python 3.14

### Libraries

- Pandas
- Matplotlib
- SQLite3
- Streamlit
- NumPy

### Database

SQLite Database

File:

data/farm.db

---

## Modules

### sensor_simulator.py

Generates realistic sensor values for multiple farm zones.

### irrigation_logic.py

Determines irrigation pump status.

### alerts.py

Generates warning alerts.

### database.py

Handles SQLite operations.

Functions:

- create_table()
- insert_data()

### analytics.py

Calculates performance metrics.

### report_generator.py

Generates daily monitoring reports.

### dashboard.py

Provides graphical data visualization.

---

## Monitoring Zones

The system simulates:

- Zone-A
- Zone-B
- Zone-C
- Zone-D

Each zone continuously generates agricultural data.

---

## Features

- Multi-zone monitoring
- Automated irrigation
- Alert generation
- Historical data storage
- CSV export
- PNG chart generation
- Dashboard visualization
- Report generation
