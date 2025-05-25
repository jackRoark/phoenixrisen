# get execPrice from closedOrders fror this orderID, then
# calculate the tp and sl and pass back, so that tp and sl are
# based on actual executed price instead of mark

from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[0] / 'gcf_aroon_v3'))
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fns_misc
thisSubAcct = 'neun' # |||||||||||||||||||||||||||||||||||||||||||||||||||||||||
exchange    = fn_getExchangeForThisSubAcct(thisSubAcct)
from decimal import Decimal


def fn_getTpSlFromExecPrice(orderID_createResponse, symbol_phemex, dateStartEpoch, greenLine):
    execPriceRp = '7432'
    params_fetchedClosedOrders = {
        'symbol'   : symbol_phemex, 
        'currency' : 'USDT', 
        'ordStatus': '7', #1 New(5), PartiallyFilled(6), Untriggered(1), Filled(7), Canceled(8) 
        'ordType'  : '1', #3 Market(1),Limit(2),Stop(3),StopLimit(4),MarketIfTouched(5),LimitIfT...
        'start'    : dateStartEpoch, # 'end': fn_epochIso('2025-04-23 16:43:00'), 
        'offset'   : 0, 
        'limit'    : '200', # change this
        'withCount': 'true'}
    print('params::', params_fetchedClosedOrders)
    json_orderHistory = exchange.fetchClosedOrders(params=params_fetchedClosedOrders)

    for order in json_orderHistory:
        # you don't have to do much conditionals because the params did it for you
        # and we're finding by orderID
        orderID_closedOrder = order['info'].get('orderId')
        if orderID_closedOrder == orderID_createResponse:
            execPriceRp = order['info'].get("execPriceRp")

    execPrice = Decimal(execPriceRp)
    execPrice = Decimal("0.1009")
    

    # debug````````````````````````````````````````````````````````````````````  
    print('execPriceRp::', execPriceRp)
    import datetime
    from datetime import timezone
    print('dateStartEpoch::', datetime.datetime.fromtimestamp(int(dateStartEpoch)/ 1e3, tz=timezone.utc))
    # debug^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^ 
    

    # =e + ( (e-sl) * r)  # entry, sl, rr (0.60_)
    sl = Decimal(greenLine)
    rr = Decimal('0.60')
    tp = execPrice + ( (execPrice-sl) * rr)
    
    # priceSell_sl = execPrice * 1.0200 # $1.020	2.00%	sell - sl - highest
    # priceBuy_tp  = execPrice * 1.0060 # $1.006	0.60%	buy  - tp - high
    # priceSell_tp = execPrice * 0.9940 # $0.994 -0.60%	sell - tp - low
    # priceBuy_sl  = execPrice * 0.9800 # $0.980 -2.00%	buy  - sl - lowest
    
    # the values were kept precise with Decimal, now make them float again
    dict_tpSlExec = {
                    'priceSell_sl' : float(sl),
                    'priceBuy_tp ' : float(tp) ,
                    'priceSell_tp' : float(tp),
                    'priceBuy_sl ' : float(sl) 
                    }

    return dict_tpSlExec
        
dictFromFn = fn_getTpSlFromExecPrice("d53108e4-1659-479d-8ebd-36da35c80ccd", "REXUSDT", "1746535200000", "0.0997")

print(dictFromFn[tp])

# on a buy, if the price kept falling below the greenLine, abort altogether
