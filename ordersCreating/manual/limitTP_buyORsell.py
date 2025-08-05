#region: foo
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import * 
sys.path.append(str(Path(__file__).resolve().parents[1] / 'gcf_placeOrderLoop'))
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fns_misc, fn_contractQty
# import datetime
# timeStart = datetime.datetime.utcnow()
# print("time_______Start", timeStart)

#endregion
thisSubAcct = 'gift' #||||||||||||**111111111|||||||||||||||||||||||||||||||||||||||||
#region: foo
exchange = fn_getExchangeForThisSubAcct(thisSubAcct)
messages = '' # 'prefix'   

#endregion
# -------------------------------------------------------------------
coin    =  ('tree').upper() # |||||**222222222||||||||||||||||||||||||||||||||||||
tv_side = 'short'          # |||||**33333333333||||||||||||||||||||||||||||||||||||||||
percentOfAccount = 0.03 # ||||||||**444444444||||||||||||||||||||||||||||||||||||||
size             = 0 # ||||||||**444444444||||||||||||||||||||||||||||||||||||||
#region: symbo, orderbook, mark
symbol_phemex = fn_phemexSymbolFromTVsymbol(coin)
# orderBook = exchange.fetch_order_book(symbol_phemex, limit=1)
# bestBid   = orderBook['bids'][0][0]
# bestAsk   = orderBook['asks'][0][0]
# print(f'bestBid::{bestBid} bestAsk::{bestAsk}')
# tv_close            = best_bidfuck tv
mark = fn_markPrice(symbol_phemex)['markPrice']
#endregion
# just prefix percentOfAccount with number to force size. ex 70.06
# int_amountContracts = 293.4  # get using a fn of openPositions.py
if percentOfAccount < 1:
    int_amountContracts = fn_contractQty(symbol_phemex, mark, percentOfAccount, thisSubAcct) #bestBid/either one
else:
    int_amountContracts = size
# 0.60/2.00
# priceSell_sl = mark * 1.0200 # $1.020 +2.00%	sell - sl - highest |  1.26  = * 0.0126
priceBuy_tp  = mark * 1.0060 # $1.006 +0.60%	buy  - tp - high    |  1.26  = * 0.0126
priceSell_tp = mark * 0.9940 # $0.994 -0.60%	sell - tp - low     | -1.26  = * 0.9874
# priceBuy_sl  = mark * 0.9800 # $0.980 -2.00%	buy  - sl - lowest  | -1.26  = * 0.9874
# 1.26
# priceSell_sl = mark * 1.0126 # $1.020 +1.26%	sell - sl - highest 
priceBuy_tp  = mark * 1.0126 # $1.006 +1.26%	buy  - tp - high    
priceSell_tp = mark * 0.9874 # $0.994 -1.26%	sell - tp - low     
# priceBuy_sl  = mark * 0.9874 # $0.980 -1.26%	buy  - sl - lowest  
signalID = str(fn_epochIso('now_epoch'))

# print(f'''
# coin               :: {coin}
# positionSide       :: {tv_side       }
# int_amountContracts:: {int_amountContracts}
# mark               :: {mark               }
# priceSell_sl       :: {priceSell_sl       }
# priceBuy_tp        :: {priceBuy_tp        }
# priceSell_tp       :: {priceSell_tp       }
# priceBuy_sl        :: {priceBuy_sl        }
# ''')

# not finished, but why not just do it on the adnin? for bulk reasons?
#region: hedge & lev
# 1.) oneway/hedged-------------------------------------------------------------
this_setPositionModeResponse = exchange.set_position_mode(hedged=True, symbol=symbol_phemex)
# messages = messages + f'this_setPositionModeResponse::{this_setPositionModeResponse}<BR>\n'
# print(messages)

# 2.) leverage (cross and max leverage)-----------------------------------------
params = {'hedged': True}
setThisLev = fn_maxLeverage(symbol_phemex) * -1 #negative makes it cross
this_setLeverageResponse = exchange.set_leverage(leverage=setThisLev, symbol=symbol_phemex, params=params)
# messages = messages + f'this_setLeverageResponse::{this_setLeverageResponse}<BR>\n'
# print(messages)
#endregion


# 3.) the long================================entry long==============================================long entry
if tv_side == 'long':
    type   = "Market"
    side   =  "Buy"
    amount = int_amountContracts
    price  = None
    params = {
        'posSide': 'Long',
        # 'stopLoss': {'triggerPrice': priceBuy_sl},
        'clOrdID': 'Le ' + signalID # long entry
    }
    b_entrySuccessful = False
    try:
        thisBuyResponse = exchange.createOrder(symbol_phemex, type, side, amount, price, params)
        messages = messages + f'''
            leavesQtyRq::{thisBuyResponse['info']['leavesQtyRq']}
            orderType::::{thisBuyResponse['info']['orderType']}
            priceRp::::::{thisBuyResponse['info']['priceRp']}
            side:::::::::{thisBuyResponse['info']['side']}
            priceBuy_sl::
            stopLossRp:::{thisBuyResponse['info']['stopLossRp']}
            symbol:::::::{thisBuyResponse['info']['symbol']}
            '''
        # execStatus = thisBuyResponse['info']['execStatus']
        ordStatus  = thisBuyResponse['info']['ordStatus']
        # messages = messages + f'execStatus::{execStatus}\n'
        # messages = messages + f'ordStatus:::{ordStatus}\n'
        if ordStatus != 'Suspended':
            b_entrySuccessful = True
    except Exception as e:
        thisErrorMessage = str(e)
        messages = messages + f'long_ERROR_quit::{thisErrorMessage}\n'
    # `````````````````````````````````````````tp long`````````````````````````````````````````````long tp limit
    type   = "Limit"
    side   =  "Sell"
    amount = int_amountContracts
    price  = priceBuy_tp
    params = {
        'posSide': 'Long',
        'clOrdID': "Lt " + signalID, # long tp
        "triggerType": "ByLastPrice", 
        'closeOnTrigger': True
    }
    if b_entrySuccessful == True:
        try:
            thisOrderResponse = exchange.createOrder(symbol_phemex, type, side, amount, price, params)
            messages = messages + f'''
            orderType::::{thisOrderResponse['info']['orderType']}
            orderQtyRq:::{thisOrderResponse['info']['orderQtyRq']}
            priceBuy_tp::{priceBuy_tp}
            priceRp::::::{thisOrderResponse['info']['priceRp']}
            side:::::::::{thisOrderResponse['info']['side']}
            symbol:::::::{thisOrderResponse['info']['symbol']}
            '''
        except Exception as e:
            thisErrorMessage = str(e)
            messages = messages + f'long_tp_ERROR::{thisErrorMessage}\n'
# 4.) the short==============================entry short=============================================short entry
elif tv_side == 'short':
    type   = "Market"
    side   =  "Sell"
    amount = int_amountContracts
    price  = None
    params = {
        'posSide': 'Short',
        # 'stopLoss': {'triggerPrice': priceSell_sl},
        'clOrdID': 'Se ' + signalID # short entry
    }
    b_entrySuccessful = False
    try:
        thisSellResponse = exchange.createOrder(symbol_phemex, type, side, amount, price, params)
        messages = messages + f'''
            leavesQtyRq:::{thisSellResponse['info']['leavesQtyRq']}
            orderType:::::{thisSellResponse['info']['orderType']}
            priceRp:::::::{thisSellResponse['info']['priceRp']}
            side::::::::::{thisSellResponse['info']['side']}
            stopLossRp::::{thisSellResponse['info']['stopLossRp']}
            symbol::::::::{thisSellResponse['info']['symbol']}
            '''
        # execStatus = thisSellResponse['info']['execStatus']
        ordStatus  = thisSellResponse['info']['ordStatus']
        # messages = messages + f'execStatus::{execStatus}\n'
        # messages = messages + f'ordStatus:::{ordStatus}\n'
        if ordStatus != 'Suspended':
            b_entrySuccessful = True
    except Exception as e:
        thisErrorMessage = str(e)
        messages = messages + f'short_ERROR::{thisErrorMessage}\n'
    # ```````````````````````````````````````tp short`````````````````````````````````````````````short tp limit
    type   = "Limit"
    side   =  "Buy"
    amount = int_amountContracts
    price  = priceSell_tp
    params = {
        'posSide': 'Short',
        'clOrdID': "St " + signalID, # short tp
        "triggerType": "ByLastPrice", 
        'closeOnTrigger': True,
        'reduceOnly': True,
    }
    if b_entrySuccessful == True:
        try:
            thisOrderResponse = exchange.createOrder(symbol_phemex, type, side, amount, price, params)
            messages = messages + f'''
            orderType:::::{thisOrderResponse['info']['orderType']}
            orderQtyRq::::{thisOrderResponse['info']['orderQtyRq']}
            priceSell_tp::{priceBuy_tp}
            priceRp:::::::{thisOrderResponse['info']['priceRp']}
            side::::::::::{thisOrderResponse['info']['side']}
            symbol::::::::{thisOrderResponse['info']['symbol']}
            \n'
            '''
        except Exception as e:
            thisErrorMessage = str(e)
            messages = messages + f'short_tp_ERROR::{thisErrorMessage}\n'
# no order creation-------------------------------------------------------------
else:
    messages = messages + f'::no order creation::\n'
    
print(messages)