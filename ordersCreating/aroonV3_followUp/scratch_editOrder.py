#region
# from conditionalPositions_loopCheck.py
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import * 
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroonHTFs_v2'))
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fns_misc
import pandas as pd
pd.set_option('display.max_rows', 1001)
pd.set_option('display.max_columns', 1002)
pd.set_option('display.width', 1003)
pd.set_option('display.max_colwidth', 150)
import json

#endregion
thisSubAcct = 'sieben'
exchange = fn_getExchangeForThisSubAcct(thisSubAcct)

symbol = 'BTCUSDT'
orderQtyRq = 0.002
posSide = 'Long'
# entry -----------------
orderID = 'aaaaaaaaaaaaaaaaaaaaaaaaaaa' 
stopPxRp = 29941
# TP --------------------
orderID_tp = '1f370b0f-29d8-4872-875d-57af2aa6a25f' 
stopPxRp_current = 66621.2
stopPxRp_new_tp  = 66200
# SL --------------------
orderId_sl = "c68e670d-a56c-4ffc-90fb-fe699b9530cb",
stopPxRp_current = 64632.2
stopPxRp_new_sl  = 64000
# TS --------------------
orderId_TS = '4f36e148-4e11-4fe6-a89a-98bec36a08e4'
pegPriceType = 'TrailingTakeProfitPeg'
pegOffsetValueRp = 111
stopPxRp_new_TS  = 66222

params_editOrder  =  {
    'symbol'          : symbol ,           # *    
    'orderID'         : orderId_TS ,          # *
    # 'origClOrdID'     : origClOrdID ,      #         
    # 'clOrdID'         : 'trying to keep Size="PositionSize"' ,#   this was giving "API Signature verification failed.""  
    # 'price'           : price ,            #   
    # 'priceRp'         : priceRp ,          #     
    # 'orderQtyRq'      : orderQtyRq ,       # * DON'T need to keep 'PositionSize' as Size
    'stopPxRp'        : stopPxRp_new_TS ,         # *
    # 'takeProfitRp'    : takeProfitRp ,     # *
    # 'stopLossRp'      : stopLossRp ,       # *
    'pegOffsetValueRp': pegOffsetValueRp , #              
    'pegPriceType'    : pegPriceType ,     # * LastPeg, MidPricePeg, MarketPeg, PrimaryPeg, TrailingStopPeg, TrailingTakeProfitPeg
    # 'triggerType'     : triggerType ,      # * ByMarkPrice, ByIndexPrice, ByLastPrice, ByAskPrice, ByBidPrice, ByMarkPriceLimit, ByLastPriceLimit
    'posSide'         : posSide            # * "Long" / "Short" for hedge mode
} 

id	   = orderId_TS # * 
symbol = symbol     # *                                                                         TURNS out you don't need 
type   = 'market'   # * 'market' or 'limit'                                                     TURNS out you don't need         
side   = 'sell'     # * 'buy' or 'sell'                                                         TURNS out you don't need     
amount = orderQtyRq # * how much of currency you want to trade in units of base currency (size) TURNS out you don't need                                                             
# price  = ignored in market orders

#                  phemex.editOrder(id, symbol, type, side, amount[, price, params])
list_editOrder = exchange.editOrder(id, symbol,                             params=params_editOrder)
# list_editOrder = exchange.editOrder(id, symbol, type, side, amount, params=params_editOrder)
if len(list_editOrder) == 0:print('empty');quit()
printed = fn_jsonResultsToFile('editOrder', list_editOrder, inboundIsJSON=True, appendDateSuffix=False, sort_keys=False)
print("open this file for json returned: ", printed)



















