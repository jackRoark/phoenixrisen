# private_ws.py
# for ping/heartbeat, see 
# https://chatgpt.com/g/g-jbcU3fCMN-algo-trading/c/698723d5-a014-832e-95b1-a42e522c255e
import asyncio
import json
import time
import hmac
import hashlib
import websockets
from tabulate import tabulate
from fns_markDouglas import fn_addTPs, fn_logResult, fn_addSLs, fn_closeNow  # Only this!--ai said
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[3] / 'commonToAll'))
from myFunctions import fn_epochIso
sys.path.append(str(Path(__file__).resolve().parents[2] / 'gcf_pSAR'))
from fns_ccxt import fn_getExchangeForThisSubAcct
from datetime import datetime, timedelta, timezone
import contextlib
#region: log_file---------------------------------------------------------------
log_file_raw = open("ordersCreating\manual\localWebsockets\log_raw.txt", "a")
def fn_logRaw(raw_str):
    log_file_raw.write(f"[{fn_epochIso('now_iso')}] {raw_str}\n---\n")  # Prefix timestamp + separator for readability
    log_file_raw.flush()  # Instant write, no buffering delay
#endregion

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

# outside of private_ws() because heartbeat does not need subscription or 
# authorization because it operates at the WebSocket transport layer, not the 
# Phemex JSON-RPC layer
async def heartbeat(ws):
    try:
        while True:
            await ws.ping()
            
            # TEMP DEBUG: prove heartbeat is alive (no protocol claims)
            print(f"[heartbeat] ws.ping() sent @ {datetime.now(timezone.utc).isoformat()}")
            
            await asyncio.sleep(5)
    except asyncio.CancelledError:
        print("[heartbeat] cancelled (websocket shutting down)")
    except websockets.exceptions.ConnectionClosed:
        print("[heartbeat] websocket already closed")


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

        # start heartbeat task
        heartbeat_task = asyncio.create_task(heartbeat(ws))

        # received data
        try:
            while True:
                raw = await ws.recv()
                fn_logRaw(raw)

                msg = json.loads(raw)
                # await handle_message(msg)
                
                if 'orders_p' in msg:                
                    await handle_position_update(msg)
                # if "index_market24h" in msg:
                #     handle_position_update(msg)
                # if "accounts_p" in msg:
                #     handle_position_update(msg)
                
        # except asyncio.TimeoutError:
        #     fn_logRaw("recv() timed out: no websocket messages received within 30 seconds; "
        #               "exiting receive loop")

        # finally:
        #     fn_logRaw("receive loop exited; cancelling heartbeat task and closing websocket")
        #     heartbeat_task.cancel()
        #     with contextlib.suppress(asyncio.CancelledError):
        #         await heartbeat_task

        except websockets.exceptions.ConnectionClosed as e:
            fn_logRaw(f"websocket closed by server: code={e.code}, reason={e.reason}, the whole e::{e}")

        except Exception as e:
            fn_logRaw(f"websocket error: {e}")

        finally:
            fn_logRaw("websocket receive loop exited; shutting down heartbeat, cuz you'll be starting it again")
            heartbeat_task.cancel()
            with contextlib.suppress(asyncio.CancelledError):
                await heartbeat_task
        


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
        actionBy_    = order.get("actionBy")
        symbol_      = order.get("symbol")
        side_        = order.get("side")
        posSide_     = order.get("posSide")
        
        ordType_     = order.get("ordType")
        ordStatus_   = order.get("ordStatus")
        execStatus_   = order.get("execStatus")
        clOrdID_     = order.get("clOrdID")
        
        orderQty_    = order.get("orderQty")
        curPosSize_  = order.get("curPosSize")
        execQty_     = order.get("execQty")
        closedSize_  = order.get("closedSize")
        
        priceRp_     = order.get("priceRp")
        execPriceRp_ = order.get("execPriceRp")
        
        #region: tp1&tp2, tp1&tp2 --insert tp1 & tp2 ****WHEN MARKET ENTERS****** -------------------- TP1,TP2,TP3, SL0,   TP1,TP2,SL0,   TP1,TP2,SL0
        if (
            is_within_last_Q_minutes(1, transactTimeNs_) # when debug, don't process old orders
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
            # off since st is sl00
            # _, stringForLog_fromMarkDouglas_addSLs = await fn_addSLs(symbol_, posSide_ , curPosSize_, execPriceRp_, clOrdID_) # -------SL0
            # fn_logResult("market entry occurred,::INSERTED SL0--" + stringForLog_fromMarkDouglas_addSLs)
            
            _, stringForLog_fromMarkDouglas_addTPs = await fn_addTPs(symbol_, side_ , curPosSize_, execPriceRp_, clOrdID_) # --------TP1 & TP2
            fn_logResult("market entry occurred,::INSERTED T12--" + stringForLog_fromMarkDouglas_addTPs) 
        #endregion    
            
        #region: sl1 sl2, sl1 sl2 --insert sl1 [, sl2] when ****WHEN TP LIMIT CLOSES*****--------------SL1 SL2   SL1 SL2   SL1 SL2   SL1 SL2   
        elif (
            is_within_last_Q_minutes(1, transactTimeNs_) # when debug, don't process old orders
            and ordStatus_ == "Filled"
            # and closedSize_ > 0
            and ordType_ == "Limit"
            and (
            (side_ == "Sell" and posSide_ == "Long"  and clOrdID_[0:1:1] == 'L' ) or # or: if clOrdID_.startswith('L1'):
            (side_ == "Buy"  and posSide_ == "Short" and clOrdID_[0:1:1] == 'L' )
            )
        ):
            _, stringForLog_fromMarkDouglas = await fn_addSLs(symbol_, posSide_ , curPosSize_, clOrdID_)
            #region: stringForLog_fromHere
            # stringForLog_fromHere = (
            #             f"{str(fn_epochIso(order.get('actionTimeNs'  )))[5:26:1]}," +
            #             f"{str(fn_epochIso(order.get('transactTimeNs')))[5:26:1]}," +
            #             f"{actionBy_}," +
            #             f"{symbol_}," +
            #             f"{side_}," +
            #             f"{posSide_}," +
                        
            #             f"{ordType_}," +
            #             f"{ordStatus_}," +
            #             f"{clOrdID_}," +
                        
            #             f"execQty_:::::{execQty_}," +
            #             f"closedSize_::{closedSize_}," +
            #             f"orderQty_::::{orderQty_}," +
            #             f"curPosSize_::{curPosSize_}," +
                        
            #             f"execPriceRp_::{execPriceRp_}"
            # )
            #endregion
            fn_logResult("tp1 or tp2 hit::::::::::INSERTED S12--" + stringForLog_fromMarkDouglas)
            # print(someSTring_fromMarkDouglas)
        #endregion
        
        #region: close now, close now, close now when ******SL REJECTED CREATErEJECTED *****--------------CL2  CL2  CL2  CL2  CL2  CL2  CL2  CL2  
        elif (
            is_within_last_Q_minutes(1, transactTimeNs_) # when debug, don't process old orders
            and ordStatus_  == "Rejected"
            and execStatus_ == "CreateRejected"
            and ordType_ == "Stop"
            and (
            (side_ == "Sell" and posSide_ == "Long"  and clOrdID_[0:1:1] == 'S' ) or
            (side_ == "Buy"  and posSide_ == "Short" and clOrdID_[0:1:1] == 'S' )
            )
        ):
            _, stringForLog_fromMarkDouglas = await fn_closeNow(symbol_, side_, posSide_ )
            #region: stringForLog_fromHere 
            # (replace stringForLog_fromMarkDouglas with stringForLog_fromHere)
            stringForLog_fromHere = (
                        f"{str(fn_epochIso(order.get('actionTimeNs'  )))[5:26:1]}," +
                        f"{actionBy_}," +
                        f"{symbol_}," +
                        f"{side_}," +
                        f"{posSide_}," +
                        
                        f"{ordType_}," +
                        f"{ordStatus_}," +
                        f"{clOrdID_}," #+
                        
                        # f"execQty_:::::{execQty_}," +
                        # f"closedSize_::{closedSize_}," +
                        # f"orderQty_::::{orderQty_}," +
                        # f"curPosSize_::{curPosSize_}," +
                        
                        # f"execPriceRp_::{execPriceRp_}"
            )
            #endregion
            fn_logResult("stop CreateRejected:::::CLOSE now C2--" + stringForLog_fromMarkDouglas)
            print("stringForLog_fromHere::", stringForLog_fromHere)
        #endregion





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
    # import csv
    # with open('D:\_\gitRepos\phoenixRisen\ordersCreating\manual\localWebsockets\websocket_entryCurrent.csv', 'w', newline='') as file:
    #     writer = csv.writer(file)
    #     headers= headers_                                 # tabulate's headers
    #     writer.writerow(headers)
    #     writer.writerows(data) # tabulate's list of lists
    # print(f'ctrl-click: D:\_\gitRepos\phoenixRisen\ordersCreating\manual\localWebsockets\websocket_entryCurrent.csv')
    
asyncio.run(private_ws())


