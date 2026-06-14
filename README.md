# 🌱 IoT Smart Agriculture Monitoring Platform

## 📌 Project Overview

The IoT Smart Agriculture Monitoring Platform is an industry-oriented IoT simulation project designed to monitor environmental conditions in agricultural fields and automate irrigation decisions.

The system simulates multiple agricultural zones using virtual sensors and continuously generates data such as temperature, humidity, soil moisture, light intensity, and water level. The collected data is processed, stored, analyzed, visualized, and used to generate automated reports and alerts.

This project demonstrates how IoT technologies can be applied to smart farming without requiring physical hardware.

---

# 🎯 Problem Statement

Traditional farming often relies on manual observation and irrigation management, which can lead to:

- Water wastage
- Delayed response to environmental changes
- Reduced crop productivity
- Inefficient resource utilization
- Lack of historical monitoring data

Farmers need an intelligent monitoring system capable of tracking environmental conditions, generating alerts, and assisting with irrigation decisions.

This project addresses these challenges through a virtual IoT-based smart agriculture monitoring platform.

---

# 🌐 IoT Concepts Used

This project incorporates core IoT concepts commonly used in industrial monitoring systems:

## Sensor Simulation

Virtual sensors generate agricultural data similar to real-world devices.

Parameters monitored:

- Temperature
- Humidity
- Soil Moisture
- Light Intensity
- Water Level

---

## Multi-Node Monitoring

The farm is divided into multiple monitoring zones:

- Zone-A
- Zone-B
- Zone-C
- Zone-D

Each zone operates as an independent virtual sensor node.

---

## Data Acquisition

Sensor data is continuously collected and processed.

---

## Automation Logic

The system automatically determines irrigation requirements based on soil moisture values.

Example:

```text
IF Soil Moisture < 35%
THEN Pump = ON
```

---

## Alert Generation

The platform generates alerts when abnormal conditions occur.

Examples:

```text
HIGH_TEMP
LOW_SOIL
LOW_WATER
```

---

## Data Storage

Historical data is stored in SQLite for analysis and reporting.

---

## Data Analytics

The system computes:

- Average Temperature
- Average Humidity
- Average Soil Moisture
- Pump Usage Statistics
- Alert Statistics

---

## Data Visualization

Environmental trends are visualized using generated charts and dashboards.

---

# 🔧 Hardware / Simulation Components

## Physical Hardware

No physical hardware required.

---

## Virtual Components

### Virtual Sensor Nodes

Simulated farm zones generating sensor readings.

### SQLite Database

Stores historical sensor data.

### Analytics Engine

Processes collected data.

### Report Generator

Creates automated reports.

### Dashboard

Displays trends and farm statistics.

---

# 🏗️ System Architecture

```text
+----------------------+
| Virtual Sensor Nodes |
| Zone-A               |
| Zone-B               |
| Zone-C               |
| Zone-D               |
+----------+-----------+
           |
           v
+----------------------+
| Sensor Simulator     |
+----------+-----------+
           |
           v
+----------------------+
| Irrigation Logic     |
+----------+-----------+
           |
           v
+----------------------+
| Alert Engine         |
+----------+-----------+
           |
           v
+----------------------+
| SQLite Database      |
| farm.db             |
+----------+-----------+
           |
     +-----+-----+
     |           |
     v           v
+---------+  +---------+
|Analytics|  | Reports |
| Engine  |  | Module  |
+----+----+  +----+----+
     |            |
     +------+-----+
            |
            v
+----------------------+
| Dashboard & Charts   |
+----------------------+
```

---

# 🚀 Features

## Monitoring Features

- Multi-zone farm monitoring
- Real-time sensor simulation
- Environmental condition tracking

---

## Automation Features

- Automated irrigation decisions
- Threshold-based monitoring
- Intelligent alert generation

---

## Data Features

- SQLite database storage
- Historical data collection
- CSV export

---

## Visualization Features

- Temperature trend analysis
- Soil moisture trend analysis
- Humidity trend analysis
- Pump status distribution
- Zone comparison charts

---

## Reporting Features

- Automated report generation
- Performance metrics
- Monitoring summaries

---

# 📂 Folder Structure

```text
IoT-Smart-Agriculture-Monitoring-System/

├── src/
│   ├── sensor_simulator.py
│   ├── database.py
│   ├── irrigation_logic.py
│   ├── alerts.py
│   ├── analytics.py
│   ├── report_generator.py
│   ├── dashboard.py
│
├── data/
│   ├── farm.db
│   └── sensor_data.csv
│
├── docs/
│   ├── architecture.md
│   ├── implementation.md
│   └── project_report.md
│
├── images/
│   ├── temperature_trend.png
│   ├── humidity_trend.png
│   ├── soil_moisture_trend.png
│   ├── pump_status_distribution.png
│   └── zone_comparison.png
│
├── outputs/
│   ├── logs/
│   │   └── system.log
│   │
│   └── reports/
│       └── daily_report.txt
│
├── README.md
├── requirements.txt
├── .gitignore
└── main.py
```

---

# ▶️ How to Run

## Step 1: Clone Repository

```bash
git clone https://github.com/VarshaSavalagi/IoT-Enabled-Smart-Agriculture-Monitoring-Automation-Platform.git
cd IoT-Smart-Agriculture-Monitoring-System
```

---

## Step 2: Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

---

## Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Step 4: Run Application

```bash
python main.py
```

---

## Step 5: Launch Dashboard

```bash
streamlit run src/dashboard.py
```

---

# 📊 Sample Output

```text
======================================================================
MONITORING CYCLE 1/20
======================================================================

Node ID        : Zone-A
Temperature    : 31.45 °C
Humidity       : 67.20 %
Soil Moisture  : 22.80 %
Light          : 842.11 Lux
Water Level    : 45.60 %
Pump Status    : ON
Alerts         : LOW_SOIL
Timestamp      : 2026-06-09 20:05:10

Node ID        : Zone-B
Temperature    : 28.73 °C
Humidity       : 58.91 %
Soil Moisture  : 66.43 %
Light          : 732.54 Lux
Water Level    : 78.21 %
Pump Status    : OFF
Alerts         :
Timestamp      : 2026-06-09 20:05:10
```

---

# 📈 Generated Outputs

The project automatically generates:

## Database

```text
data/farm.db
```

---

## CSV Export

```text
data/sensor_data.csv
```

---

## Reports

```text
outputs/reports/daily_report.txt
```

Example:

```text
SMART AGRICULTURE REPORT

total_records: 80
avg_temperature: 31.4
avg_humidity: 63.2
avg_soil: 54.8
pump_on_count: 18
alert_count: 12
```

---

## Charts

```text
images/
├── temperature_trend.png
├── humidity_trend.png
├── soil_moisture_trend.png
├── pump_status_distribution.png
└── zone_comparison.png
```

---

# 🎓 Learning Outcomes

Through this project, the following concepts were learned and implemented:

### IoT Fundamentals

- Sensor data acquisition
- Environmental monitoring
- Multi-node architectures

### Python Development

- Modular project design
- Data processing
- Automation logic

### Databases

- SQLite database management
- Data insertion and retrieval
- Historical data storage

### Data Analytics

- Statistical analysis
- Trend analysis
- Performance metrics

### Data Visualization

- Matplotlib chart generation
- Dashboard development
- Monitoring interfaces

### Software Engineering

- Project architecture
- Code modularization
- Documentation
- Version control with GitHub

### Smart Agriculture

- Irrigation automation
- Environmental monitoring
- Precision farming concepts

---

# 🔮 Future Enhancements

- MQTT Integration
- ESP32 Hardware Integration
- ThingSpeak Cloud Connectivity
- Mobile Dashboard
- Predictive Analytics
- Machine Learning-Based Irrigation Control
- Weather API Integration
- Real-Time Notifications

---
