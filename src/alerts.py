def generate_alerts(data):

    alerts = []

    if data["soil_moisture"] < 35:
        alerts.append("LOW_SOIL")

    if data["temperature"] > 40:
        alerts.append("HIGH_TEMP")

    if data["water_level"] < 20:
        alerts.append("LOW_WATER")

    return alerts