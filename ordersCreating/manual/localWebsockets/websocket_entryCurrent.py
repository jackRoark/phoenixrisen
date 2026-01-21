# private_ws.py
import asyncio
import json
import time
import hmac
import hashlib
import websockets
from tabulate import tabulate
from fns_markDouglas import fn_addTPs, fn_logResult  # Only this!

from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[3] / 'commonToAll'))
from myFunctions import fn_epochIso
sys.path.append(str(Path(__file__).resolve().parents[2] / 'gcf_pSAR'))
from fns_ccxt import fn_getExchangeForThisSubAcct

from datetime import datetime, timedelta, timezone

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
            # print('raw::', raw)
            msg = json.loads(raw)

            if 'orders_p' in msg:                
                await handle_position_update(msg)
            # if "index_market24h" in msg:
            #     handle_position_update(msg)
            # if "accounts_p" in msg:
            #     handle_position_update(msg)ordersCreating\manual\tickshare\init_shared_prices.py

def is_within_last_Q_minutes(Q: int, actionTimeNs: int)-> bool:
    actionTime_utc = datetime.fromtimestamp(actionTimeNs / 1_000_000_000, tz=timezone.utc)
    now_utc = datetime.now(timezone.utc)
    return (now_utc - actionTime_utc) <= timedelta(minutes=Q)


async def handle_position_update(msg):
    # print(json.dumps(msg, indent=2))
    
    

    # DISPLAY 1of2 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    print("$$$$$$$$$$$$$$$$$$ UPDATE FROM PHEMEX $$$$$$$$$$$$$$$$$$$$$$$$$$$$:")
    data = []
    

    for order in msg["orders_p"]:
        # handle position update inside display loop, here at the top
        # 1. Grab the value you need
        actionTimeNs_ = order.get("actionTimeNs")
        actionBy_ = order.get("actionBy")
        symbol_       = order.get("symbol")
        side_         = order.get("side")
        posSide_         = order.get("posSide")
        ordStatus_    = order.get("ordStatus")
        execQty_      = order.get("execQty")
        execPriceRp_  = order.get("execPriceRp")
        
        if (is_within_last_Q_minutes(1, actionTimeNs_)
            and ordStatus_ == "Filled" 
            and actionBy_ == "ByUser"
            # and closedSize_ == 0
            and (
            (posSide_ == "Long"  and side_ == "Buy") or
            (posSide_ == "Short" and side_ == "Sell")
            )
        ):
            # 2. Pass it to your other function immediately
                                        # (f_coin, f_side, f_size, f_execPrice)
            _, result = await fn_addTPs(symbol_, side_, execQty_, execPriceRp_)
            # _, result = await fn_addTPs("bard", "long", asdf, asdf0) 
            fn_logResult(result)

    #   DISPLAY 2of2 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        data.append([
                str(fn_epochIso(order.get("actionTimeNs")))[5:26:1],
                # ("🕔 " if is_within_last_Q_minutes(1,actionTimeNs_) else "⛔ ") + str(fn_epochIso(order.get("actionTimeNs")))[5:26:1],
                str(fn_epochIso(order.get("transactTimeNs")))[5:26:1], 

                order.get("action"),
                order.get("actionBy"),
                order.get("symbol"),
                # forTPadd_symbol,
                order.get("side"),
                # forTPadd_side,
                order.get("posSide"),
                order.get("ordType"),
                order.get("ordStatus"),
                # forTPadd_ordStatus,
                order.get("execStatus"),
                f"{float(order.get('curAssignedPosBalanceRv')):.2f}",

                order.get("orderQty"),
                order.get("execQty"),
                # forTPadd_execQty,
                order.get("closedSize"),
                order.get("cumQty"),

                order.get("tpPxRp"),
                order.get("takeProfitRp"),
                order.get("slPxRp"),
                order.get("stopLossRp"),

                order.get("stopPxRp"),
                order.get("priceRp"),
                order.get("execPriceRp"),
                # forTPadd_execPriceRp,

                order.get("feeRateRr"),
                f"{float(order.get('execFeeRv')):.2f}",
                f"{float(order.get('cumFeeRv')):.2f}",
                f"{float(order.get('execValueRv')):.2f}",
                f"{float(order.get('cumValueRv')):.2f}",
                f"{float(order.get('closedPnlRv')):.2f}",
                f"{float(order.get('curAccBalanceRv')):.2f}"
            ])
        
    # data.sort(key=lambda x: (x[4], x[3], x[1]), reverse=True)
    headers_ = [
        "actionTimeNs",
        # "actionTimeNs".ljust(25),
        "transactTimeNs",
        "action",
        "actionBy",
        "symbol",
        "side",
        "posSide",
        "ordType",
        "ordStatus",
        "execStatus",
        "capbRv¹", # *curAssignedPosBalanceRv
        "orderQty",
        "execQty",
        "closedSize",
        "cumQty",
        "tpPxRp",
        "takeProfitRp",
        "slPxRp",
        "stopLossRp",
        "stopPxRp",
        "priceRp²", # priceRp² -- for limit trigger; when market, this is garbage
        "execPriceRp",
        "feeRateRr",
        "execFeeRv",
        "cumFeeRv",
        "execValueRv",
        "cumValueRv",
        "closedPnlRv",
        "cabRv³" # cabRv³ (curAccBalanceRv) -- Balance (without Unrealized PNL; iow: Total Equity - Unrealized PNL)
        ]
    dateWithFooter = data + [headers_]
    print(tabulate(data, headers_, tablefmt="pipe"))
    # DISPLAY end ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    # Write to CSV -------------
    import csv
    with open('D:\_\gitRepos\phoenixRisen\ordersCreating\manual\localWebsockets\websocket_entryCurrent.csv', 'w', newline='') as file:
        writer = csv.writer(file)
        headers= headers_                                 # tabulate's headers
        writer.writerow(headers)
        writer.writerows(data) # tabulate's list of lists
    print(f'ctrl-click: D:\_\gitRepos\phoenixRisen\ordersCreating\manual\localWebsockets\websocket_entryCurrent.csv')
    
asyncio.run(private_ws())


