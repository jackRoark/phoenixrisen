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
thisSubAcct = 'gift' # ||||||||||||||||||||||||||||||||||||||||||||||||||||||||||

symbols_openPositions = list(set(fn_positionAlreadyOpen('all', thisSubAcct)))
    

print(symbols_openPositions)

exchange = fn_getExchangeForThisSubAcct(thisSubAcct)
tableData = [] # for tabulate

# loop through symbols from openPositions---------------------------------------
for symbol in symbols_openPositions:
    
    
    openOrders_symbol = exchange.fetchOpenOrders(symbol)
    counter = 1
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
            if side == 'Sell':
                stopPxRp_new = bestAsk * 0.995
            elif side == 'Buy':
                stopPxRp_new = bestBid * 1.005
            else:
                stopPxRp_new = 61615
            
            params_editOrder  =  {
                'symbol'          : symbol ,       # *    
                'stopPxRp'        : fn_decimalize(stopPxRp_new, 4),  # *
                'posSide'         : posSide,          # * "Long" / "Short" for hedge mode
                'orderID'         : orderID        # *
            } 
            print(params_editOrder)
            
            list_editOrder = exchange.editOrder(orderID, symbol, params=params_editOrder)
            print(list_editOrder)
        # else:
        #     stopPxRp_new = 77777        
            headers = ['c',
                    'symbol'       ,
                    'ordStatus'    ,
                    'orderType'    ,
                    'side'         ,
                    'priceRp'      ,
                    'bestBid',
                    'bestAsk',
                    'stopPxRp'     ,
                    'stopPxRp_new',
                    'stopDirection',
                    'orderID'
                    ]
            tableData.append([
                counter,
                symbol       ,
                ordStatus    ,
                orderType    ,
                side         ,
                priceRp      ,
                bestBid,
                bestAsk,
                stopPxRp     ,
                stopPxRp_new,
                stopDirection,
                orderID      
            ])
            counter += 1
    
print(tabulate(tableData, headers=headers, tablefmt="pipe"))
