# private_ws.py
import asyncio
import json
import time
import hmac
import hashlib
import websockets
from tabulate import tabulate

from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[3] / 'commonToAll'))
from myFunctions import fn_epochIso

API_KEY = "31ab9955-959d-432a-a9e0-2b11f08a924b"
API_SECRET = "_6j015KLO0kHb2c3rY--RF7VfV1uUG68UjkbmDXnfckwMTM4MWQ4MC0yZDNkLTQ1MTAtOTY4MC1iN2RmOGY1Mjg1MGE"
URI = "wss://ws.phemex.com"

def sign(expiry: int) -> str:
    msg = f"{API_KEY}{expiry}"
    return hmac.new(
        API_SECRET.encode(),
        msg.encode(),
        hashlib.sha256
    ).hexdigest()

async def private_ws():
    async with websockets.connect(URI) as ws:
        expiry = int(time.time()) + 60

        auth_msg = {
            "method": "user.auth",
            "params": ["API", API_KEY, sign(expiry), expiry],
            "id": 111
        }
        await ws.send(json.dumps(auth_msg))

        sub_msg = {
            "method": "aop_p.subscribe",
            "params": [],
            "id": 222
        }
        await ws.send(json.dumps(sub_msg))

        while True:
            raw = await ws.recv()
            # print('raw::', raw)
            msg = json.loads(raw)

            if 'positions_p' in msg:                
                handle_position_update(msg)
            # if "index_market24h" in msg:
            #     handle_position_update(msg)
            # if "accounts_p" in msg:
            #     handle_position_update(msg)

def handle_position_update(msg):
    print("$$$$$$$$$$$$$$$$$$ UPDATE FROM PHEMEX $$$$$$$$$$$$$$$$$$$$$$$$$$$$:")
    # print(json.dumps(msg, indent=2))
    data = []
    for order in msg["orders_p"]:
        action_              = order.get("action")
        actionBy_            = order.get("actionBy")
        actionTimeNs_        = order.get("actionTimeNs")
        addedSeq_            = order.get("addedSeq")
        data.append([action_, actionBy_,  
                     str(fn_epochIso(actionTimeNs_))[2:26:1], 
                     addedSeq_])
        
    data.sort(key=lambda x: (x[4], x[3], x[1]), reverse=True)
    headers_ = ["action_", "actionBy_", "actionTimeNs_", "addedSeq_"]
    print(tabulate(data, headers_, tablefmt="pipe"))
    

asyncio.run(private_ws())
