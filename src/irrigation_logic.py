def check_pump(soil_moisture):

    if soil_moisture < 35:
        return "ON"

    return "OFF"