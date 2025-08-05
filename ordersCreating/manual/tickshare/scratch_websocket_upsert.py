import asyncio
import json
import websockets
from shared_price_writer import upsert_price


async def subscribe_to_mark_price():
    uri = "wss://ws.phemex.com"
    async with websockets.connect(uri) as websocket:
        # Multiple subscription messages, unique ids per subscription
        subscriptions = [
            {"id": 1, "method": "tick_p.subscribe", "params": [".MBTCUSDT"]},
            {"id": 2, "method": "tick_p.subscribe", "params": [".METHUSDT"]},
            {"id": 3, "method": "tick_p.subscribe", "params": [".MXRPUSDT"]},
        ]

        # Send each subscription message
        for sub in subscriptions:
            await websocket.send(json.dumps(sub))
            print(f"Sent subscription: {sub}")

        # Listen indefinitely for messages
        while True:
            response = await websocket.recv()
            data = json.loads(response)
            # print("Received:", data)

            if "tick_p" in data:
                symbol     = data["tick_p"]["symbol"]
                last_price = data["tick_p"]["last"]
                # Cache latest price in Redis
                # print(f"Updated Redis: {symbol} = {last_price}")
                upsert_price(symbol, last_price)
            else:
                print("tick_p wasn't in data")

if __name__ == "__main__":
    asyncio.run(subscribe_to_mark_price())
