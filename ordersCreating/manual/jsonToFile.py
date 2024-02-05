# from ta\closedPNL\getOrderHistoryQ.py
# did this to see why ask was null in ordersCreating\scratch__fn_contractQty.py
# but then was gonna use it for 
#     api.phemex.com/exchange/public/cfg/v2/products
#     api.phemex.com/public/products

from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import *
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroonHTFs_v2')) # fn_getExchangeForThisSubAcct in fns_ccxt
from fns_ccxt import *

thisSubAcct = 'eins'                                                #|||||
# ********************************************************
exchange = fn_getExchangeForThisSubAcct(thisSubAcct)
# ********************************************************   

thisSymbol = fn_phemexSymbolFromTVsymbol('grt')                     #|||||
print('thisSymbol:::', thisSymbol)

params_fetchedOpenOrders   = {'symbol': thisSymbol} # symbol has to be first argumanet in function, instead of in params
params_fetchedClosedOrders = {'symbol': thisSymbol, 'currency': 'USDT', 'ordStatus':'', 'ordType':'', 'start': fn_epochIso('2024-01-10'), 'end': '', 'offset': 0, 'limit': 200, 'withCount':''} # currency*, start*, end*, offset*, limit*

list_fetchTicker = exchange.fetchTicker( symbol=thisSymbol)
written = fn_jsonResultsToFile('fetchTicker', list_fetchTicker, inboundIsJSON=True, appendDateSuffix=False, sort_keys=True)
print('success!, ctrl-click: ', written)
