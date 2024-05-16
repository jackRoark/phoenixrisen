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
thisSubAcct = 'eins'
exchange = fn_getExchangeForThisSubAcct(thisSubAcct)

params_editOrder  =  {
'symbol'  : symbol ,
'orderID'  : orderID ,
'origClOrdID'  : origClOrdID ,
'clOrdID'  : clOrdID ,
'price'  : price ,
'priceRp'  : priceRp ,
'orderQtyRq'  : orderQtyRq ,
'stopPxRp'  : stopPxRp ,
'takeProfitRp'  : takeProfitRp ,
'stopLossRp'  : stopLossRp ,
'pegOffsetValueRp'  : pegOffsetValueRp ,
'pegPriceType'  : pegPriceType ,
'triggerType'  : triggerType ,
'posSide'  : posSide

} 

list_closedOrders = exchange.fetchClosedOrders(
                                                # symbol_phemex,  # comment out for all 2of2 #||||||||||||||||||||||||||||||||
                                                params=params_fetchedClosedOrders)
if len(list_closedOrders) == 0:print('empty');quit()
printed = fn_jsonResultsToFile('fetchClosedOrders',    list_closedOrders   , inboundIsJSON=True, appendDateSuffix=False, sort_keys=False)
print("open this file for json returned: ", printed)