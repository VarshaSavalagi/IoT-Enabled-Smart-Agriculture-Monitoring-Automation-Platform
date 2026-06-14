import json

def publish_data(data):

    payload = json.dumps(data)

    print(
        f"Published: {payload}"
    )