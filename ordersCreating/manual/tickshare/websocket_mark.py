import asyncio
import json
import websockets
from scratch_readyTickersForWebsocket import result

print(result)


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
            print(data)

asyncio.run(subscribe_to_mark_price())