import requests
import json

# Your Cloud Run URL
CLOUD_RUN_URL = "https://us-central1-pid--mothers-day.cloudfunctions.net/gcf--alert-receive"

# JSON orders
json_orders = [{'thisTimeBarClose': '2025.04.21 12:01:00', 'ticker': '1000SHIBUSDT', 'side': 'short'}, {'thisTimeBarClose': '2025.04.21 12:01:00', 'ticker': 'SUIUSDT', 'side': 'short'}, {'thisTimeBarClose': '2025.04.21 12:01:00', 'ticker': 'ARBUSDT', 'side': 'short'}, {'thisTimeBarClose': '2025.04.21 12:01:00', 'ticker': 'ETCUSDT', 'side': 'short'}, {'thisTimeBarClose': '2025.04.21 12:01:00', 'ticker': 'POLUSDT', 'side': 'short'}, {'thisTimeBarClose': '2025.04.21 12:01:00', 'ticker': 'NEARUSDT', 'side': 'short'}, {'thisTimeBarClose': '2025.04.21 12:01:00', 'ticker': 'WUSDT', 'side': 'short'}, {'thisTimeBarClose': '2025.04.21 12:01:00', 'ticker': 'HIGHUSDT', 'side': 'short'}, {'thisTimeBarClose': '2025.04.21 12:01:00', 'ticker': 'LINKUSDT', 'side': 'short'}, {'thisTimeBarClose': '2025.04.21 12:01:00', 'ticker': 'GLMUSDT', 'side': 'short'}, {'thisTimeBarClose': '2025.04.21 12:01:00', 'ticker': 'ATAUSDT', 'side': 'short'}, {'thisTimeBarClose': '2025.04.21 12:01:00', 'ticker': 'ONGUSDT', 'side': 'short'}, {'thisTimeBarClose': '2025.04.21 12:01:00', 'ticker': '1000FLOKIUSDT', 'side': 'short'}, {'thisTimeBarClose': '2025.04.21 12:01:00', 'ticker': 'ARKMUSDT', 'side': 'short'}, {'thisTimeBarClose': '2025.04.21 12:01:00', 'ticker': 'WIFUSDT', 'side': 'short'}, {'thisTimeBarClose': '2025.04.21 12:01:00', 'ticker': 'LTCUSDT', 'side': 'short'}, {'thisTimeBarClose': '2025.04.21 12:01:00', 'ticker': 'POPCATUSDT', 'side': 'short'}, {'thisTimeBarClose': '2025.04.21 12:01:00', 'ticker': 'BCHUSDT', 'side': 'short'}, {'thisTimeBarClose': '2025.04.21 12:01:00', 'ticker': 'MKRUSDT', 'side': 'short'}, {'thisTimeBarClose': '2025.04.21 12:01:00', 'ticker': 'PENDLEUSDT', 'side': 'short'}, {'thisTimeBarClose': '2025.04.21 12:01:00', 'ticker': 'HBARUSDT', 'side': 'short'}, {'thisTimeBarClose': '2025.04.21 12:01:00', 'ticker': 'ONDOUSDT', 'side': 'short'}, {'thisTimeBarClose': '2025.04.21 12:01:00', 'ticker': 'AVAXUSDT', 'side': 'short'}, {'thisTimeBarClose': '2025.04.21 12:01:00', 'ticker': 'LEVERUSDT', 'side': 'short'}, {'thisTimeBarClose': '2025.04.21 12:01:00', 'ticker': 'HIFIUSDT', 'side': 'short'}, {'thisTimeBarClose': '2025.04.21 12:01:00', 'ticker': 'ENAUSDT', 'side': 'short'}, {'thisTimeBarClose': '2025.04.21 12:01:00', 'ticker': 'TRBUSDT', 'side': 'short'}, {'thisTimeBarClose': '2025.04.21 12:01:00', 'ticker': 'GALAUSDT', 'side': 'short'}, {'thisTimeBarClose': '2025.04.21 12:01:00', 'ticker': 'ZETAUSDT', 'side': 'short'}, {'thisTimeBarClose': '2025.04.21 12:01:00', 'ticker': 'FETUSDT', 'side': 'short'}, {'thisTimeBarClose': '2025.04.21 12:01:00', 'ticker': 'NEOUSDT', 'side': 'short'}, {'thisTimeBarClose': '2025.04.21 12:01:00', 'ticker': 'ARUSDT', 'side': 'short'}, {'thisTimeBarClose': '2025.04.21 12:01:00', 'ticker': 'SEIUSDT', 'side': 'short'}, {'thisTimeBarClose': '2025.04.21 12:01:00', 'ticker': 'STXUSDT', 'side': 'short'}, {'thisTimeBarClose': '2025.04.21 12:01:00', 'ticker': 'DOTUSDT', 'side': 'short'}]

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