import requests
import json

# Your Cloud Run URL
CLOUD_RUN_URL = "https://us-central1-pid--mothers-day.cloudfunctions.net/gcf--alert-receive"

# JSON orders
json_orders = [
    {
        "thisTimeBarClose": "2025.04.21 12:01:00",
        "ticker": "avax",
        "side": "long"
    },
    {
        "thisTimeBarClose": "2025.04.21 12:01:00",
        "ticker": "mtl",
        "side": "long"
    },
    {
        "thisTimeBarClose": "2025.04.21 12:01:00",
        "ticker": "jto",
        "side": "long"
    },
    {
        "thisTimeBarClose": "2025.04.21 12:01:00",
        "ticker": "metis",
        "side": "long"
    },
    {
        "thisTimeBarClose": "2025.04.21 12:01:00",
        "ticker": "swell",
        "side": "long"
    },
    {
        "thisTimeBarClose": "2025.04.21 12:01:00",
        "ticker": "sol",
        "side": "long"
    },
    {
        "thisTimeBarClose": "2025.04.21 12:01:00",
        "ticker": "dot",
        "side": "long"
    }
]

# Headers
headers = {
    "Content-Type": "application/json"
}

# Loop through each order and send POST request
for order in json_orders:
    # Prepare the payload
    payload = {
        "thisTimeBarClose": order["thisTimeBarClose"],
        "ticker": order["ticker"],
        "side": order["side"]
    }
    
    # Send POST request
    try:
        response = requests.post(CLOUD_RUN_URL, headers=headers, data=json.dumps(payload))
        response.raise_for_status()  # Raise an error for bad status codes
        print(f"Successfully sent order: {payload}, Response: {response.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"Failed to send order: {payload}, Error: {e}")

import datetime
print(
      f'{datetime.datetime.utcnow()} UTC') 