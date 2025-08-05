import asyncio
import json
import websockets

async def subscribe_to_mark_price():

    uri = "wss://ws.phemex.com"
    
    async with websockets.connect(uri) as websocket:
        # Try multiple subscription methods
        subscriptions = [
            {"id": 1, 
             "method": "tick_p.subscribe", 
             "params": [".MBTCUSDT"]},
            {"id": 1, 
             "method": "tick_p.subscribe", 
             "params": [".METHUSDT"]},
            {"id": 1, 
             "method": "tick_p.subscribe", 
             "params": [".MXRPUSDT"]},
        ]
        for sub in subscriptions:
            await websocket.send(json.dumps(sub))
        
        while True:
            response = await websocket.recv()
            data = json.loads(response)
            print(data)

asyncio.run(subscribe_to_mark_price())