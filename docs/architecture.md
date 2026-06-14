# IoT Smart Agriculture Monitoring Platform

## System Architecture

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
| Data Collection Layer|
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
|Analytics|  | Alerts  |
| Engine  |  | Engine  |
+----+----+  +----+----+
     |            |
     +------+-----+
            |
            v
+----------------------+
| Report Generator     |
+----------+-----------+
           |
           v
+----------------------+
| Dashboard            |
| Streamlit            |
+----------------------+
