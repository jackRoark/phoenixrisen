# DEP because of websocket_mark_kline.py
# if you ever want to go back to using this, revert
# to all file versions before yesterday's edits to
# all relevant files in tickshare:
#   init_shared_prices.py
#   scratch_readyTickersForWebsocket.py
#   shared_price_reader.py
#   shared_price_writer.py
#   tickers_config.py
#   websocket_mark.py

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

✅ Updated .MZROUSDT to 1.9623 (history kept)
✅ Updated .MSYNUSDT to 0.0629 (history kept)
✅ Updated .MPIPPINUSDT to 0.3138 (history kept)
✅ Updated .MGUNUSDT to 0.02867 (history kept)
✅ Updated .MMETUSDT to 0.2564 (history kept)
✅ Updated .MRIVERUSDT to 45.076 (history kept)
✅ Updated .MCYSUSDT to 0.1997 (history kept)
✅ Updated .MELSAUSDT to 0.11911 (history kept)
✅ Updated .MFIGHTUSDT to 0.017955 (history kept)
✅ Updated .MROSEUSDT to 0.02003 (history kept)