#region
# from ordersCreating\aroonV3_followUp\scratch_editOrder.py, version:
# 3435f358032cbef0978ed009c7af1eb079a459f7
#$ git cat-file -p 3435f358032cbef0978ed009c7af1eb079a459f7:ordersCreating/aroonV3_followUp/scratch_editOrder.py 
# > ordersCreating/aroonV3_followUp/scratch_fn_updateSL.py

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
orderId_sl = "fe97645e-81f2-455f-99e9-6914504383ae",
stopPxRp_current = 64632.2
stopPxRp_new_sl  = 64000

def fn_updateSL(thisSubAcct, symbol, orderID_tp, stopPxRp_new_sl, posSide):
    
    thisSubAcct = 'sieben'
    exchange = fn_getExchangeForThisSubAcct(thisSubAcct)

    params_editOrder  =  {
        'symbol'          : symbol ,           # *    
        'orderID'         : orderID_tp ,          # *
        # 'origClOrdID'     : origClOrdID ,      #         
        # 'clOrdID'         : 'trying to keep Size="PositionSize"' ,#   this was giving "API Signature verification failed.""  
        # 'price'           : price ,            #   
        # 'priceRp'         : priceRp ,          #     
        # 'orderQtyRq'      : orderQtyRq ,       # * DON'T need to keep 'PositionSize' as Size
        'stopPxRp'        : stopPxRp_new_sl ,         # *
        # 'takeProfitRp'    : takeProfitRp ,     # *
        # 'stopLossRp'      : stopLossRp ,       # *
        # 'pegOffsetValueRp': pegOffsetValueRp , #              
        # 'pegPriceType'    : pegPriceType ,     # * LastPeg, MidPricePeg, MarketPeg, PrimaryPeg, TrailingStopPeg, TrailingTakeProfitPeg
        # 'triggerType'     : triggerType ,      # * ByMarkPrice, ByIndexPrice, ByLastPrice, ByAskPrice, ByBidPrice, ByMarkPriceLimit, ByLastPriceLimit
        'posSide'         : posSide            # * "Long" / "Short" for hedge mode
    } 
    
    id	   = orderID_tp 

    try:
        list_editOrder = exchange.editOrder(id, symbol, params=params_editOrder)
        return list_editOrder
    except Exception as e:
        thisErrorMessage = str(e)
        return thisErrorMessage


print(fn_updateSL('sieben', 'BBUSDT', 'orderID_tp', stopPxRp_new_sl, 'posSide'))















