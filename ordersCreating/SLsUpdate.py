#region: foo
# https://x.com/i/grok?conversation=1898511547602723231
# above was for limits but I'm converting it to a bulk SL update
# but this has to be put in a loop since fetch_open_orders requires symbol
# see old work at onenote>...>manual close-all-trades>"sl=0 (update sl/tp)"
# ordersCreating\aroonV3_followUp\openPositions_loopCheck.property
# ordersCreating\aroonV3_followUp\scratch_fn_updateSL.py
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[1] / 'commonToAll'))
from myFunctions import *
sys.path.append(str(Path(__file__).resolve().parents[0] / 'gcf_aroon_v3'))
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fns_misc
import time
from tabulate import tabulate
#endregion
thisSubAcct       = 'sechs' # |||||||||||||||||||||||||||||||||||||||||||||||||||
priceDeltaPercent = 0.002  # 0.005 = (0.5 / 100) half a percent, 0.5% ||||||||||||||||||

symbols_openPositions = list(set(fn_positionAlreadyOpen('all', thisSubAcct)))
    
if symbols_openPositions:
    print(symbols_openPositions)
else:
    print('empty')
    quit()

exchange = fn_getExchangeForThisSubAcct(thisSubAcct)
tableData = [] # for tabulate
messages   = 'nuthingYet\n'
counter = 1

# loop through symbols from openPositions---------------------------------------
for symbol in symbols_openPositions:
    
    
    openOrders_symbol = exchange.fetchOpenOrders(symbol)
    stopPxRp_new = 7432
    for openOrder in openOrders_symbol:
        
        symbol        = openOrder['info']['symbol']
        ordStatus     = openOrder['info']['ordStatus']
        orderType     = openOrder['info']['orderType']
        side          = openOrder['info']['side']
        priceRp       = openOrder['info']['priceRp']
        stopPxRp      = openOrder['info']['stopPxRp']
        stopDirection = openOrder['info']['stopDirection']
        orderID       = openOrder['info']['orderID']
        orderBook     = exchange.fetch_order_book(symbol, limit=1)
        bestBid       = orderBook['bids'][0][0]
        bestAsk       = orderBook['asks'][0][0]
        posSide = 'Long' if side == 'Sell' else 'Short' if side == 'Buy' else 'error'
        
        # if SL-----------------------------------------------------------------
        if orderType == 'Stop':
            # long, tryna sell, so the SL is just under the ask
            doIt = False
            if side == 'Sell':
                stopPxRp_new = bestAsk * 0.995
                if stopPxRp_new > float(stopPxRp):
                    doIt = True
            elif side == 'Buy':
                stopPxRp_new = bestBid * 1.005
                if stopPxRp_new < float(stopPxRp):
                    doIt = True
            else:
                stopPxRp_new = 61615
            
            params_editOrder  =  {
                'symbol'          : symbol ,       # *    
                'stopPxRp'        : fn_decimalize(stopPxRp_new, 4),  # *
                'posSide'         : posSide,          # * "Long" / "Short" for hedge mode
                'orderID'         : orderID        # *
            } 
            print(params_editOrder)
            
            newOrderStatus = 'nuthin'
            if doIt:
                try:
                    list_responseEditOrder = exchange.editOrder(orderID, symbol, params=params_editOrder)
                    newOrderStatus = list_responseEditOrder['info']['ordStatus']
                    messages += f'$$$ newOrderStatus::{newOrderStatus}\n'
                except Exception as e:
                    thisErrorMessage = str(e)
                    messages += f'$$$ thisErrorMessage::{thisErrorMessage}\n'
            else:
                messages = f'$$$ doIt={doIt}, no change\n'
            print(messages)
        # else:
        #     stopPxRp_new = 77777        
            headers = ['c',
                    'symbol'       ,
                    'ordStatus'    ,
                    'orderType'    ,
                    'side'         ,
                    # 'priceRp'      ,
                    'bestBid',
                    'bestAsk',
                    'stopPxRp'     ,
                    'stopPxRp_new',
                    'doIt',
                    '%', 
                    'newOrderStatus',
                    'stopDirection',
                    'orderID'
                    ]
            tableData.append([
                counter,
                symbol       ,
                ordStatus    ,
                orderType    ,
                side         ,
                # priceRp      ,
                bestBid,
                bestAsk,
                stopPxRp     ,
                stopPxRp_new,
                doIt,
                    priceDeltaPercent, 
                    newOrderStatus,
                stopDirection,
                orderID      
            ])
            counter += 1
    
print(tabulate(tableData, headers, tablefmt="pipe"))
