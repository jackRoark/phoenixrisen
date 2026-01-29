import asyncio
import json
import time
import hmac
import hashlib
import websockets
from tabulate import tabulate
from fns_markDouglas import fn_addTPs, fn_logResult  

from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[3] / 'commonToAll'))
from myFunctions import fn_epochIso
sys.path.append(str(Path(__file__).resolve().parents[2] / 'gcf_pSAR'))
from fns_ccxt import fn_getExchangeForThisSubAcct

_, key, secret = fn_getExchangeForThisSubAcct("gift")
API_KEY    = key
API_SECRET = secret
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
            msg = json.loads(raw)

            if 'positions_p' in msg:
                await update_open_positions_list(msg)

async def update_open_positions_list(msg):
    # DISPLAY 1of2 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    print("$$$$$$$$$$$$$$$$$$ open positions info $$$$$$$$$$$$$$$$$$$$$$$$$$$$:")
    
    # https://gemini.google.com/u/1/app/ef2efa0b3503b326 roark
    # the ones I want:
    base_list = ["createdAtNs", "transactTimeNs",
                "symbol", "side", "size",
                "markPriceRp", "avgEntryPriceRp", "cumClosedPnlRv",
                "leverageRr",
                "positionStatus",
                "curTermRealisedPnlRv",
                "cumTransactFeeRv",
                "cumFundingFeeRv",
                "crossSharedBalanceRv"
                ]
    processed_rows = []
    for position in msg["positions_p"]:
        row = {}
        for k in base_list:
            val = position.get(k)
            # 1. Skip logic if value is None
            if val is None or val == 0 or val == "0":
                row[k] = None
                continue
            # 2. Apply formatting based on key suffix or name
            if k.endswith("Ns"):
                row[k] = str(fn_epochIso(val))[2:26]
            elif k.endswith(("Rv") or "size" in k): # "Rp", 
                row[k] = f"{float(val):.2f}"
            else:
                row[k] = val
            processed_rows.append(row)

    print(tabulate(processed_rows, "keys", tablefmt="pipe"))     
asyncio.run(private_ws())