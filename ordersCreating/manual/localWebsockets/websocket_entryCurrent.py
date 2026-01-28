# private_ws.py
import asyncio
import json
import time
import hmac
import hashlib
import websockets
from tabulate import tabulate
from fns_markDouglas import fn_addTPs, fn_logResult, fn_addSLs  # Only this!--ai said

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
        transactTimeNs_ = order.get("transactTimeNs")
        actionBy_     = order.get("actionBy")
        symbol_       = order.get("symbol")
        side_         = order.get("side")
        posSide_      = order.get("posSide")
        clOrdID_      = order.get("clOrdID")
        
        ordType_      = order.get("ordType")
        ordStatus_    = order.get("ordStatus")
        
        execQty_      = order.get("execQty")
        closedSize_   = float(order.get("closedSize"))
        orderQty_     = float(order.get("orderQty"))
        curPosSize_   = float(order.get("curPosSize"))
        
        execPriceRp_  = order.get("execPriceRp")
        
        # TP1, TP2 TP1--insert TP1, TP2 when market enters -------------------- TP1, TP2 TP1, TP2 TP1, TP2 TP1, TP2 TP1, TP2 TP1, TP2
        if (
            is_within_last_Q_minutes(1, transactTimeNs_) # when debug don't process old orders
            and ordStatus_ == "Filled" 
            and actionBy_ == "ByUser"
            # and closedSize_ == 0
            and (
            (side_ == "Buy"  and posSide_ == "Long" )  or
            (side_ == "Sell" and posSide_ == "Short")
            )
            # now I know it could've just been 
            # if clOrdID[0:3:1] == '[MBe|MSe]' # [M]arket [B]uy/[S]ell [e]ntry
            # and ordStatus_ == "Filled" 
        ):
            # 2. Pass it to your other function immediately (then do displaying)
                                     # (f_coin , f_side, f_size   , f_execPrice )
            _, result = await fn_addTPs(symbol_, side_ , curPosSize_, execPriceRp_)
            # _, result = await fn_addTPs("bard", "long", asdf, asdf0) 
            fn_logResult("market entry occurred, inserted tp1, tp2--" + result)
            
        # SL SL SL SL -- tp Limit closes, insert SL1 [, SL2] ? -----------------SL SL SL SL SL SL SL SL SL SL SL SL SL SL SL SL SL 
        # *just log for now*
        elif (
            is_within_last_Q_minutes(1, transactTimeNs_) # when debug don't process old orders
            and ordStatus_ == "Filled"
            # and closedSize_ > 0
            and ordType_ == "Limit"
            and (
            (side_ == "Sell" and posSide_ == "Long"  and clOrdID_[0:1:1] == 'L' ) or
            (side_ == "Buy"  and posSide_ == "Short" and clOrdID_[0:1:1] == 'L' )
            )
        ):
                                       # (f_coin , f_side, f_size*   , f_execPrice )  *size is appened to clOrID, send whole thing
            _, result = await fn_addSLs(symbol_, side_ , curPosSize_, execPriceRp_, clOrdID_)
            #region: debug
            result = (
                        f"{str(fn_epochIso(order.get('actionTimeNs'  )))[5:26:1]}," +
                        f"{str(fn_epochIso(order.get('transactTimeNs')))[5:26:1]}," +
                        f"{actionBy_}," +
                        f"{symbol_}," +
                        f"{side_}," +
                        f"{posSide_}," +
                        
                        f"{ordType_}," +
                        f"{ordStatus_}," +
                        f"{clOrdID_}," +
                        
                        f"execQty_:::::{execQty_}," +
                        f"closedSize_::{closedSize_}," +
                        f"orderQty_::::{orderQty_}," +
                        f"curPosSize_::{curPosSize_}," +
                        
                        f"execPriceRp_::{execPriceRp_}"
            )
            #endregion
            fn_logResult("tp1[tp2] hit, trying inserted SL--" + result)
        
        else:
            # DEBUG
            # result = (
            #             f"GIRLS, WHAT JUST HAPPENED?," +
            #             f"{str(fn_epochIso(order.get('transactTimeNs')))[5:26:1]}," +
            #             f"{actionBy_}," +
            #             f"{symbol_}," +
            #             f"{side_}," +
            #             f"{posSide_}," +
            #             f"{clOrdID_}," +
            #             f"ordType_::{ordType_}," +
            #             f"ordStatus_::{ordStatus_}," +
            #             f"orderQty_::{orderQty_}," +
            #             f"execPriceRp_::{execPriceRp_}"
            # )
            # fn_logResult(result)
            pass


    #   DISPLAY 2of2 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        data.append([
                str(fn_epochIso(order.get("actionTimeNs")))[5:26:1],
                # ("🕔 " if is_within_last_Q_minutes(1,transactTimeNs_) else "⛔ ") + str(fn_epochIso(order.get("actionTimeNs")))[5:26:1],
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
                order.get("clOrdID"),
                # f"{float(order.get('curAssignedPosBalanceRv')):.2f}",

                order.get("curPosSize"),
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
        "clOrdID",
        # "capbRv¹", # *curAssignedPosBalanceRv
        
        "orderQty",
        "curPosSize",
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


