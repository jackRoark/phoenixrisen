#region: foo
# from SLsUpdate.py
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[1] / 'commonToAll'))
from myFunctions import *
sys.path.append(str(Path(__file__).resolve().parents[0] / 'gcf_pSAR'))
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fns_misc
from tabulate import tabulate
#endregion
thisSubAcct       = 'gift' #|||||||||||||||||||||||||||||||||||||||||||||||||||
priceDeltaPercent = 0.001 # 0.005 = (0.5 / 100) half a percent, 0.5% ||||||||||||||||||
# **********check if off for if >/< current limit
symbols_openPositions = list(set(fn_positionAlreadyOpen('all', thisSubAcct)))
    
if symbols_openPositions:
    print(symbols_openPositions)
else:
    print('empty')
    quit()

exchange, _, _ = fn_getExchangeForThisSubAcct(thisSubAcct)
# ^^ already called in fn_positionAlreadyOpen
tableData = [] # for tabulate
messages   = 'nuthingYet\n'
counter = 1

# override for just these:
# symbols_openPositions = ['PORTALUSDT', 'DYMUSDT'] # |||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
# loop through symbols from openPositions---------------------------------------
for symbol in symbols_openPositions:
    
    
    openOrders_symbol = exchange.fetchOpenOrders(symbol)
    stopPxRp_new = 7432
    headers = ['c',
        'symbol'       ,
        'ordStatus'    ,
        'posSide',
        
        'orderType'    ,
        'side'         ,
        'priceRp'      ,
        # 'bestBid',
        # 'bestAsk',
        'mark',
        'priceRp'     ,
        'priceRp_new',
        'doIt',
        '%', 
        # 'new_ordStatus',
        # 'stopDirection',
        # 'new_execStatus',
        'orderID'
        ]
    for openOrder in openOrders_symbol:
        
        symbol        =       openOrder['info']['symbol']
        ordStatus     =       openOrder['info']['ordStatus']
        orderType     =       openOrder['info']['orderType']
        side          =       openOrder['info']['side']
        priceRp       = float(openOrder['info']['priceRp'])
        # stopPxRp      = float(openOrder['info']['stopPxRp'])
        # stopDirection =       openOrder['info']['stopDirection']
        orderID       =       openOrder['info']['orderID']
        mark          = fn_markPrice(symbol)['markPrice']
        posSide = 'Long' if side == 'Sell' else 'Short' if side == 'Buy' else 'error'
        
        # if limit-----------------------------------------------------------------
        if orderType == 'Limit':
            doIt = False
            # long, so the mark is bleow current limit, so set new limit just above mark...
            if side == 'Sell':
                priceRp_new = mark * (1 + priceDeltaPercent ) # 1.005
                # ...and only if it's an improvement (lower than before, quicker hit)
                # if priceRp_new < priceRp:
                doIt = True
            # shorting, so the mark is below above limit, so set new limit just below mark...
            elif side == 'Buy':
                priceRp_new = mark * (1 - priceDeltaPercent ) # 0.995
                # ...but only if it's an improvement (higher than before, to hit soonly-er)
                # if priceRp_new > priceRp:
                doIt = True
            else:
                priceRp_new = 61615
            
            params_editOrder = {
                'symbol'          :               symbol ,          # *    
                'priceRp'        : fn_decimalize(priceRp_new, 4), # *
                'posSide'         :               posSide,          # * "Long" / "Short" for hedge mode
                'orderID'         :               orderID           # *
            } 
            # print(params_editOrder)
            
            newOrderStatus = 'nuthin'
            if doIt:
                try:
                    list_responseEditOrder = exchange.editOrder(orderID, symbol, params=params_editOrder)
                    # print(list_responseEditOrder)
                    new_ordStatus  = list_responseEditOrder['info']['ordStatus']
                    new_execStatus = list_responseEditOrder['info']['execStatus']
                    messages += f'$$$ {symbol} newOrderStatus::{newOrderStatus}\n'
                except Exception as e:
                    thisErrorMessage = str(e)
                    messages += f'$$$ {symbol} thisErrorMessage::{thisErrorMessage}\n'
            else:
                messages = f'$$$ {symbol} doIt={doIt}, no change\n'
#             print(messages)
 
            tableData.append([
                counter,
                symbol       ,
                ordStatus    ,
                posSide,
                
                orderType    ,
                side         ,
                priceRp      ,
                # bestBid,
                # bestAsk,
                mark, 
                priceRp     ,
                priceRp_new,
                doIt,
                    priceDeltaPercent, 
                    # new_ordStatus,
                # stopDirection,
                    # new_execStatus, 
                orderID      
            ])
            counter += 1
        else:
            pass # print('orderType NEQ Limit')

print(tabulate(tableData, headers, tablefmt="pipe"))
# print(messages)

import datetime
print(f'limitUpdate local time: thisSubAcct::{thisSubAcct} now::{datetime.datetime.now()}')