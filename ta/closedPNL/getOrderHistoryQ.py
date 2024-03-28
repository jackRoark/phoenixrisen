# see also: 
# ordersCreating\queriesOrdersPhemex\openOrdersPositions.py

from pathlib import Path
import sys
# sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/gcf_mothersDay')
# sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_mothersDay'))
# import config
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import *
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroonHTFs')) # fn_getExchangeForThisSubAcct in fns_ccxt
from fns_ccxt import *

thisSubAcct = 'zwei'                                                #|||||
# ********************************************************
exchange = fn_getExchangeForThisSubAcct(thisSubAcct)
# ********************************************************   

thisSymbol = fn_phemexSymbolFromTVsymbol('mav')                     #|||||
print('thisSymbol:::', thisSymbol)

params_fetchedOpenOrders       = {'symbol': thisSymbol} # symbol has to be first argumanet in function, instead of in params
params_fetchedClosedOrders     = {'symbol': thisSymbol, 'currency': 'USDT', 'ordStatus':'', 'ordType':'', 'start': fn_epochIso('2024-01-10'), 'end': '', 'offset': 0, 'limit': 200, 'withCount':''} # currency*, start*, end*, offset*, limit*
params_fetchedClosedOrders_all = {                      'currency': 'USDT', 'ordStatus':'', 'ordType':'', 'start': fn_epochIso('2024-03-20'), 'end': '', 'offset': 0, 'limit': '' , 'withCount':''} # currency*, start*, end*, offset*, limit*
params_fetchedMyTrades         = {'symbol': thisSymbol, 'currency': 'USDT', 'execType':'' ,                                                     'offset': 0, 'limit': 200, 'withCount':''}
params_fetchedMyTrades_all     = {                      'currency': 'USDT', 'execType':'' ,                                                     'offset': 0, 'limit': 200, 'withCount':''}
params_fetchedPositions        = {                      'settle':   'USDT'}
params_fetchedPositions_one    = {'symbol': thisSymbol, 'settle':   'USDT'} # symbol has to be in params instead, for this function only

# list_fetchedOpenOrders   = exchange.fetchOpenOrders(  symbol=thisSymbol, params=params_fetchedOpenOrders    ) 
# list_fetchedClosedOrders = exchange.fetchClosedOrders(symbol=thisSymbol, params=params_fetchedClosedOrders    )
list_fetchedClosedOrders = exchange.fetchClosedOrders(                   params=params_fetchedClosedOrders_all) # omit symbol from BOTH
# list_fetchedMyTrades     = exchange.fetchMyTrades(    symbol=thisSymbol, params=params_fetchedMyTrades        )
# list_fetchedMyTrades     = exchange.fetchMyTrades(    symbol=thisSymbol, params=params_fetchedMyTrades        )
# list_fetchedPositions    = exchange.fetchPositions(                      params=params_fetchedPositions       ) 
# list_fetchedPositions    = exchange.fetchPositions(                        params=params_fetchedPositions_one   ) # symbol has t o be in params instead, for this function only
# list_fetchTicker    = exchange.fetchTicker( symbol=thisSymbol)

# fn_jsonResultsToFile('fetchOpenOrders',   list_fetchedOpenOrders  , inboundIsJSON=True, appendDateSuffix=False, sort_keys=True)
fn_jsonResultsToFile('fetchClosedOrders', list_fetchedClosedOrders, inboundIsJSON=True, appendDateSuffix=False, sort_keys=False)
# fn_jsonResultsToFile('fetchMyTrades',     list_fetchedMyTrades    , inboundIsJSON=True, appendDateSuffix=False, sort_keys=True)
# fn_jsonResultsToFile('fetchPositions',    list_fetchedPositions   , inboundIsJSON=True, appendDateSuffix=False, sort_keys=True)
# fn_jsonResultsToFile('fetchTicker',    list_fetchTicker   , inboundIsJSON=True, appendDateSuffix=False, sort_keys=True)





# jsonText = exchange.fetchMyTrades(symbol=thisSymbol)
# printed2 = fn_jsonResultsToFile("fetchMyTrades", jsonText, sort_keys=False)
# print("open this file for json returned: ", printed2)

# phemSymbol = fn_phemexSymbolFromTVsymbol('EGLDUSDT.P')
# print(phemSymbol)

# params = {'settle': 'USDT'}
# jsonText = exchange.fetch_positions(params=params)
# printed3 = fn_jsonResultsToFile("positions", jsonText, sort_keys=False)
# print("open this file for json returned: ", printed3)