

from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[1] / 'ordersCreating\gcf_placeOrderLoop'))

from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fns_misc
from decimal import Decimal
thisSubAcct = 'vier'
exchange = fn_getExchangeForThisSubAcct(thisSubAcct)
import time
messages =  f'$$--fn_placeOrderLoop::====================================================================================\n'

orderID_createResponse = "6e0e50dd-67e7-4b11-8d4f-230439205d18"
symbol_phemex  = "u1000SATSUSDT"
dateStartEpoch = 1751128277000
greenLine      = 0.0000377
    
def fn_getTpFromExecPriceAndGreenLine(orderID_createResponse, symbol_phemex, dateStartEpoch, greenLine):
    global messages
    execPriceRp = None

    params_fetchedClosedOrders = {
        'symbol'   : symbol_phemex, 
        'currency' : 'USDT', 
        'ordStatus': '7', #1 New(5), PartiallyFilled(6), Untriggered(1), Filled(7), Canceled(8) 
        'ordType'  : '1', #3 Market(1),Limit(2),Stop(3),StopLimit(4),MarketIfTouched(5),LimitIfT...
        'start'    : dateStartEpoch, # 'end': fn_epochIso('2025-04-23 16:43:00'), 
        'offset'   : 0, 
        'limit'    : '200', # change this
        'withCount': 'true'}
    # messages += f'$$--fn_placeOrderLoop::fn_getTpFromExecPriceAndGreenLine::{params_fetchedClosedOrders}\n'

    # https://chatgpt.com/g/g-cKXjWStaE-python/c/68326898-b268-8002-8043-4e3f386ccf40
    for attempt in range(10):  # Try up to 3 times (0, 1, 2)
        json_orderHistory = exchange.fetchClosedOrders(params=params_fetchedClosedOrders)
        for order in json_orderHistory:
            orderID_closedOrder = order['info'].get('orderId')
            if orderID_closedOrder == orderID_createResponse:
                execPriceRp = order['info'].get("execPriceRp")
                if execPriceRp is not None: # (found it, stop looking (even though this list is small or just one))
                    break  # Found value
        if execPriceRp is not None:
            # print(f"Attempt {attempt + 1} success::{execPriceRp}")
            messages += f'$$--fn_placeOrderLoop::fn_getTpFromExecPriceAndGreenLine::Attempt {attempt + 1} success::{execPriceRp}\n'
            print(messages)
            break  # Exit retry loop if value was found
        # print(f"Attempt {attempt + 1} failed: execPriceRp is None. Retrying in 2 sec...")
        messages += f'$$--fn_placeOrderLoop::fn_getTpFromExecPriceAndGreenLine::Attempt {attempt + 1} failed: execPriceRp is None. Retrying in 2 sec...\n'
        # messages += f'$$--fn_placeOrderLoop::fn_getTpFromExecPriceAndGreenLine::Attempt {attempt + 1} failed: params::{params_fetchedClosedOrders}\n'
        print(messages)
        time.sleep(2)  # Wait before next attempt

    execPrice = Decimal(execPriceRp)
    # https://docs.google.com/spreadsheets/d/1kJYDStarV1Ws4WUNjlKyw5ByWZA-mN5PLoYhpDdfDSI/edit?pli=1&gid=1847605743#gid=1847605743
    # =e + ( (e-sl) * r)  # entry, sl, rr (0.60_) # tpFromExec sheet
    sl = Decimal(greenLine)
    rr = Decimal('0.60')
    tp = execPrice + ( (execPrice-sl) * rr)
    # print(f'execPrice::{execPrice}, sl::{sl}, tp::{tp}')
    messages += f'$$--fn_placeOrderLoop::fn_getTpFromExecPriceAndGreenLine::execPrice::{execPrice}, sl::{sl}, tp::{tp}\n'
    # after math, convert back to float
    return float(tp)

print(fn_getTpFromExecPriceAndGreenLine(orderID_createResponse, symbol_phemex, dateStartEpoch, greenLine))