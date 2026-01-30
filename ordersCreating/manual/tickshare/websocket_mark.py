import asyncio
import json
import websockets
from scratch_readyTickersForWebsocket import result
from shared_price_writer import upsert_price
from init_shared_prices import init_shared_prices

# Initialize shared memory FIRST
print("🔄 Initializing shared memory...")
shm = init_shared_prices()
print("✅ Shared memory ready")

async def subscribe_to_mark_price():

    uri = "wss://ws.phemex.com"
    
    async with websockets.connect(uri) as websocket:
        # Try multiple subscription methods
        # subscriptions = [
        #     {"id": 1, 
        #      "method": "tick_p.subscribe", 
        #      "params": [".Mu1000CATUSDT"]}
             
        # ]
        subscriptions = result
        for sub in subscriptions:
            await websocket.send(json.dumps(sub))
        
        while True:
            response = await websocket.recv()
            data = json.loads(response)
            # print(data)
            if "tick_p" in data:
                symbol     = data["tick_p"]["symbol"]
                last_price = data["tick_p"]["last"]
                # Cache latest price in Redis
                # print(f"Updated Redis: {symbol} = {last_price}")
                upsert_price(symbol, last_price)
            else:
                print("tick_p wasn't in data")

asyncio.run(subscribe_to_mark_price())
