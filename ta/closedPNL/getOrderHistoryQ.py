# see also: 
# ordersCreating\queriesOrdersPhemex\openOrdersPositions.py
# "phemex api/ccxt api/under chart/contract history":
# https://docs.google.com/spreadsheets/d/1H30QKdCQ4lUnEnyuArTIC0TQyz92-yyKNV1yiGmRr_s/edit#gid=0
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import *
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroonHTFs')) # fn_getExchangeForThisSubAcct in fns_ccxt
from fns_ccxt import *

thisSubAcct = 'gift'                                                #|||||
# ********************************************************
exchange = fn_getExchangeForThisSubAcct(thisSubAcct)
# ********************************************************   

thisSymbol = fn_phemexSymbolFromTVsymbol('sUper')                     #|||||
print('thisSymbol:::',      )

params_fetchedOpenOrders       = {'symbol': 'skl'} # symbol has to be first argumanet in function, instead of in params
params_fetchedClosedOrders     = {'symbol': thisSymbol, 'currency': 'USDT', 'ordStatus':'', 'ordType':'', 'start': fn_epochIso('2024-01-10'), 'end': '', 'offset': 0, 'limit': 200, 'withCount':''} # currency*, start*, end*, offset*, limit*
params_fetchedClosedOrders_all = {                      'currency': 'USDT', 'ordStatus':'', 'ordType':'', 'start': fn_epochIso('2024-03-20'), 'end': '', 'offset': 0, 'limit': '' , 'withCount':''} # currency*, start*, end*, offset*, limit*
params_fetchedMyTrades         = {'symbol': thisSymbol, 'currency': 'USDT', 'execType':'' , 'ordType':'', 'start': fn_epochIso('2024-03-23'), 'end': '', 'offset': 0, 'limit': 200, 'withCount':''}
params_fetchedMyTrades_all     = {                      'currency': 'USDT', 'execType':'' ,                                                     'offset': 0, 'limit': 200, 'withCount':''}
params_fetchedPositions        = {                      'settle':   'USDT'}
params_fetchedPositions_one    = {'symbol': thisSymbol, 'settle':   'USDT'} # symbol has to be in params instead, for this function only
params_fetchOrder              = {'symbol': thisSymbol, 'orderId': '946b4bc0-48be-4329-9498-5a582f2b6aa0'} # symbol has to be in params instead, for this function only


# list_fetchedOpenOrders   = exchange.fetchOpenOrders(  symbol=thisSymbol   ) 
# list_fetchedClosedOrders = exchange.fetchClosedOrders(symbol=thisSymbol, params=params_fetchedClosedOrders    )
# list_fetchedClosedOrders = exchange.fetchClosedOrders(                   params=params_fetchedClosedOrders_all) # omit symbol from BOTH
list_fetchedMyTrades     = exchange.fetchMyTrades(    symbol=thisSymbol, params=params_fetchedMyTrades        )
# list_fetchedMyTrades     = exchange.fetchMyTrades(     params=params_fetchedMyTrades_all        )
# list_fetchedPositions    = exchange.fetchPositions(                      params=params_fetchedPositions       ) 
# list_fetchedPositions    = exchange.fetchPositions(                        params=params_fetchedPositions_one   ) # symbol has t o be in params instead, for this function only
# list_fetchTicker    = exchange.fetchTicker( symbol=thisSymbol)
# no: list_fetchOrder          = exchange.fetchOrder('946b4bc0-48be-4329-9498-5a582f2b6aa0', thisSymbol, params=params_fetchOrder)
# use fetchMyTrades instead

# fn_jsonResultsToFile('fetchOpenOrders',   list_fetchedOpenOrders  , inboundIsJSON=True, appendDateSuffix=False, sort_keys=True)
# fn_jsonResultsToFile('fetchClosedOrders', list_fetchedClosedOrders, inboundIsJSON=True, appendDateSuffix=False, sort_keys=False)
# fn_jsonResultsToFile('fetchMyTrades',     list_fetchedMyTrades    , inboundIsJSON=True, appendDateSuffix=False, sort_keys=True)
printed2 = fn_jsonResultsToFile('list_fetchedMyTrades',    list_fetchedMyTrades   , inboundIsJSON=True, appendDateSuffix=False, sort_keys=False)
# fn_jsonResultsToFile('fetchTicker',    list_fetchTicker   , inboundIsJSON=True, appendDateSuffix=False, sort_keys=True)

# jsonText = exchange.fetchMyTrades(symbol=thisSymbol)
# printed2 = fn_jsonResultsToFile("fetchOpenOrders", jsonText, sort_keys=False)
print("open this file for json returned: ", printed2)

# for activeOrder in list_fetchedOpenOrders:



params_fetchedOpenOrders = {'symbol': thisSymbol} # symbol has to be first argumanet in function, instead of in params
# list_fetchedOpenOrders = exchange.fetchOpenOrders( symbol=thisSymbol, params=params_fetchedOpenOrders    ) 
# print(list_fetchedOpenOrders)
# if len(list_fetchedOpenOrders) >= 1:
#     tv_side = 'overExtended'
# messages = messages + f'tv_side_overExtended::{tv_side}<BR>\n'