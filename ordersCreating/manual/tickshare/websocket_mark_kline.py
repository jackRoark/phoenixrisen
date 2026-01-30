# websocket_mark_kline.py
import asyncio
import json
import websockets
from scratch_readyTickersForWebsocket import processed_tickers
from shared_price_writer import upsert_price_with_timestamp  # New function!
from init_shared_prices import init_shared_prices

# Initialize shared memory
print("🔄 Initializing shared memory...")
shm = init_shared_prices()
print("✅ Shared memory ready")

async def subscribe_to_kline():
    uri = "wss://ws.phemex.com"
    
    async with websockets.connect(uri) as websocket:
        # Create subscriptions
        subscriptions = []
        for i, symbol in enumerate(processed_tickers, start=1):
            kline_symbol = symbol.replace('.M', '')
            subscription = {
                "id": i,
                "method": "kline_p.subscribe",
                "params": [kline_symbol, 60]
            }
            subscriptions.append(subscription)
        
        # Send all subscriptions
        for sub in subscriptions:
            await websocket.send(json.dumps(sub))
        
        print(f"✅ Subscribed to {len(subscriptions)} 1-minute klines")
        print("📊 Tracking last 5 minutes with intra-minute updates...")
        
        while True:
            response = await websocket.recv()
            data = json.loads(response)
            
            # Skip subscription confirmations
            if "error" in data and data["error"] is None:
                continue
            
            # Process kline_p updates
            if "kline_p" in data and "symbol" in data:
                kline_array = data["kline_p"]
                symbol_response = data["symbol"]
                symbol_with_dotM = f".M{symbol_response}"
                
                if kline_array and isinstance(kline_array[0], list):
                    latest = kline_array[0]
                    
                    if len(latest) >= 3:
                        timestamp = latest[0]  # Minute timestamp
                        close_price = float(latest[2])
                        
                        # Use the new timestamp-aware function
                        upsert_price_with_timestamp(symbol_with_dotM, timestamp, close_price)

try:
    asyncio.run(subscribe_to_kline())
except KeyboardInterrupt:
    print("\n🛑 Stopped by user")
finally:
    shm.close()