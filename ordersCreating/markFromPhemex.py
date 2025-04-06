import requests

# Phemex API base URL
base_url = "https://api.phemex.com"

# Specify the symbol (e.g., BTC/USDT perpetual futures)
symbol = "BTCUSDT"  # Use Phemex's native symbol format

# Endpoint for 24hr ticker data
endpoint = "/md/v2/ticker/24hr"
url = f"{base_url}{endpoint}?symbol={symbol}"

# Send GET request
response = requests.get(url)

# Check if request was successful
if response.status_code == 200:
    data = response.json()
    # Extract mark price (in raw units, scaled by 1e-4 typically)
    mark_price_raw = data['result']['markPriceRp']
    # mark_price = mark_price_raw / 10000  # Convert to human-readable format
    print(f"Mark Price for {symbol}: {mark_price_raw}")
else:
    print(f"Failed to fetch data: {response.status_code} - {response.text}")