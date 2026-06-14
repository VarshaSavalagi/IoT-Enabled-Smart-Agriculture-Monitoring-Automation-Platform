import random


NODES = [
    "Zone-A",
    "Zone-B",
    "Zone-C",
    "Zone-D"
]


def generate_sensor_data(node_id):

    return {

        "node_id": node_id,

        "temperature":
            round(random.uniform(20, 45), 2),

        "humidity":
            round(random.uniform(30, 90), 2),

        "soil_moisture":
            round(random.uniform(10, 100), 2),

        "light":
            round(random.uniform(100, 1000), 2),

        "water_level":
            round(random.uniform(10, 100), 2)
    }