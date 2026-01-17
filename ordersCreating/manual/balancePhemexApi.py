couldn't get it to work
DEP! use websocket

import time
import hashlib
import hmac
import requests
import json

API_KEY = '31ab9955-959d-432a-a9e0-2b11f08a924b'  # Your API key
API_SECRET = 'your_actual_api_secret'  # Replace with your real API secret
API_KEY = '31ab9955-959d-432a-a9e0-2b11f08a924b'
API_SECRET = '_6j015KLO0kHb2c3rY--RF7VfV1uUG68UjkbmDXnfckwMTM4MWQ4MC0yZDNkLTQ1MTAtOTY4MC1iN2RmOGY1Mjg1MGE'
BASE_URL = 'https://api.phemex.com'
PATH = '/g-accounts/accountPositions'  # Endpoint for hedged USDT futures

def get_signature(api_key, api_secret, expires, method, path, query=''):
    payload = f"{api_key}{expires}{method}{path}{query}"
    print(f"Raw Payload: {payload}")  # Debug raw payload
    print(f"Encoded Payload: {payload.encode()}")  # Debug encoded payload
    signature = hmac.new(api_secret.encode('utf-8'), payload.encode('utf-8'), hashlib.sha256).hexdigest()
    print(f"Signature: {signature}")  # Debug signature
    return signature

def fetch_balance(symbol='BTCUSDT', max_retries=3, delay=5):
    method = 'GET'
    query = f'?currency=USDT&symbol={symbol}'
    url = f"{BASE_URL}{PATH}{query}"
    
    # Check server time vs local time
    try:
        server_response = requests.get('https://api.phemex.com/public/time', timeout=5)
        server_time = server_response.json()['data']
        local_time = int(time.time() * 1000)
        print(f"Phemex Server Time (ms): {server_time}")
        print(f"Local Time (ms): {local_time}")
        print(f"Time Difference (ms): {abs(server_time - local_time)}")
    except Exception as e:
        print(f"Failed to fetch server time: {e}")
    
    for attempt in range(max_retries):
        expires = int(time.time() * 1000) + 60000 - 82800000  # Adjust for ~23-hour skew
        signature = get_signature(API_KEY, API_SECRET, expires, method, PATH, query)
        
        headers = {
            'x-phemex-access-token': API_KEY,
            'x-phemex-access-expires': str(expires),
            'x-phemex-access-signature': signature
        }
        print(f"Attempt {attempt + 1}/{max_retries} - Request URL: {url}")
        print(f"Headers: {headers}")
        
        try:
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            print(f"Request failed: {e}")
            if response.status_code == 401:
                print("401 Unauthorized: Check API key, secret, permissions, or system clock.")
                return None
            elif response.status_code == 429:
                print("Rate limit exceeded. Waiting before retrying...")
                time.sleep(delay)
            elif response.json().get('code') == 10500:
                print(f"Error 10500: {response.json().get('msg')}. Retrying after {delay} seconds...")
                time.sleep(delay)
            else:
                print(f"Non-recoverable error: {response.json()}")
                return None
        if attempt < max_retries - 1:
            time.sleep(delay)
    print(f"Failed after {max_retries} attempts.")
    return None

# Fetch positions for BTCUSDT
balance = fetch_balance(symbol='BTCUSDT')
if balance:
    print(json.dumps(balance, indent=2))
else:
    print("Failed to fetch balance.")