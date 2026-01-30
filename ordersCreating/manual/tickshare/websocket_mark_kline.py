# websocket_mark_kline.py
import asyncio
import json
import websockets
from scratch_readyTickersForWebsocket import processed_tickers
from shared_price_writer import upsert_price
from init_shared_prices import init_shared_prices

# Initialize shared memory
print("🔄 Initializing shared memory...")
shm = init_shared_prices()
print("✅ Shared memory ready")

async def subscribe_to_kline():
    uri = "wss://ws.phemex.com"
    
    async with websockets.connect(uri) as websocket:
        # Create subscriptions (same pattern as tick_p)
        subscriptions = []
        
        # Convert .MXXXUSDT to XXXUSDT for kline_p subscription
        for i, symbol in enumerate(processed_tickers, start=1):
            kline_symbol = symbol.replace('.M', '')
            subscription = {
                "id": i,
                "method": "kline_p.subscribe",
                "params": [kline_symbol, 60]  # 1-minute klines
            }
            subscriptions.append(subscription)
        
        # Send all subscriptions
        for sub in subscriptions:
            await websocket.send(json.dumps(sub))
        
        print(f"✅ Subscribed to {len(subscriptions)} 1-minute klines")
        print("⏳ Waiting for minute closes...")
        
        while True:
            response = await websocket.recv()
            data = json.loads(response)
            
            # Skip subscription confirmations
            if "error" in data and data["error"] is None:
                continue
            

            
            if "kline_p" in data and "symbol" in data:
                print(f"\nFULL DATA KEYS: {data.keys()}")
                print(f"Data: {json.dumps(data, indent=2)}")
                
                kline_array = data["kline_p"]
                if kline_array and isinstance(kline_array[0], list):
                    latest = kline_array[0]
                    print(f"Kline fields: timestamp={latest[0]}, interval={latest[1]}, close={latest[2]}")
                    print(f"Other fields: open={latest[3]}, high={latest[4]}, low={latest[5]}, volume={latest[6]}, turnover={latest[7]}")

try:
    asyncio.run(subscribe_to_kline())
except KeyboardInterrupt:
    print("\n🛑 Stopped by user")
finally:
    shm.close()