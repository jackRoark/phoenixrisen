# test_kline_format.py
import asyncio
import json
import websockets

async def test_format():
    uri = "wss://ws.phemex.com"
    
    async with websockets.connect(uri) as websocket:
        # Subscribe to kline
        subscription = {
            "id": 1,
            "method": "kline.subscribe",
            "params": [".MBTCUSDT", 60]
        }
        
        await websocket.send(json.dumps(subscription))
        print("📤 Sent subscription")
        
        # Get first few messages
        for i in range(3):
            response = await websocket.recv()
            data = json.loads(response)
            print(f"\n{'='*60}")
            print(f"Message {i+1}:")
            print(json.dumps(data, indent=2))
            
            if "kline" in data:
                print(f"\n📊 Kline data structure:")
                print(f"  Type: {data['kline'].get('type', 'N/A')}")
                print(f"  Symbol: {data['kline'].get('symbol', 'N/A')}")
                print(f"  Kline value type: {type(data['kline']['kline'])}")
                
                if isinstance(data['kline']['kline'], list):
                    print(f"  Kline array length: {len(data['kline']['kline'])}")
                    if data['kline']['kline']:
                        print(f"  First element: {data['kline']['kline'][0]}")
                        print(f"  Element type: {type(data['kline']['kline'][0])}")

asyncio.run(test_format())