# see also: 
# ordersCreating\queriesOrdersPhemex\openOrdersPositions.py
# import ccxt

from pathlib import Path
import sys
# sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/gcf_mothersDay')
# sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_mothersDay'))
# import config
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import *
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroonHTFs')) # fn_getExchangeForThisSubAcct in fns_ccxt
from fns_ccxt import *


# from fns_misc import *
# exchange = ccxt.phemex({ #five
#     'apiKey': '1ded46c6-9f0e-4397-b3f8-458f60bfc789',
#     'secret': 'U0x4UUILUIApyISw4n-PTOrH0_JJcQRnz03OQ_Sacwk2YjVkNzU0OS1jODkzLTQxMTMtODBjYy0yNDBkZTI1ZWQ5ZDQ',
#     'options': {
#         'defaultType': 'swap'
#     }
# })
# exchange.load_markets()
import json

thisSubAcct = 'eins'
# ********************************************************
exchange = fn_getExchangeForThisSubAcct(thisSubAcct)
# ********************************************************   


# fetchAcc = exchange.fetchAccounts()
# print(fetchAcc)
# print(exchange.fetch_used_balance())
# print("exchange.has['fetchMyTrades']"    , exchange.has['fetchMyTrades'])
# print("exchange.has['fetchPositions']"   , exchange.has['fetchPositions'])
# print("exchange.has['fetchPosition']"    , exchange.has['fetchPosition']) #None
# print("exchange.has['fetchClosedOrders']", exchange.has['fetchClosedOrders'])
# print("exchange.has['fetchOrder']"       , exchange.has['fetchOrder'])
# print("exchange.has['fetchOrders']"      , exchange.has['fetchOrders'])
print("exchange.has['fetchOpenOrder       ']", exchange.has['fetchOpdddddenOrder'])
print("exchange.has['fetchOpenOrders      ']", exchange.has['fetchOpenOrders'])
print("exchange.has['fetchClosedOrder     ']", exchange.has['fetchClosedOrder'])
print("exchange.has['fetchClosedOrders    ']", exchange.has['fetchClosedOrders'])
print("exchange.has['fetchOrder           ']", exchange.has['fetchOrder'])
print("exchange.has['fetchOrders          ']", exchange.has['fetchOrders'])
print("exchange.has['fetchMyTrades        ']", exchange.has['fetchMyTrades'])
print("exchange.has['fetchPosition        ']", exchange.has['fetchPosition'])
print("exchange.has['fetchPositions       ']", exchange.has['fetchPositions'])
print("exchange.has['fetchAccountPositions']", exchange.has['fetchAccountPositions'])
# print(fn_phemexSymbolFromTVsymbol('aave'))
thisSymbol = fn_phemexSymbolFromTVsymbol('ftm')
print('thisSymbol:::', thisSymbol)

params={'settle': 'USDT'}
# params={'symbol': thisSymbol, 'id': '418b5b65-7472-4c9c-87a4-b36d796e9b05'}
# params={'settle': 'USDT', 'symbol': thisSymbol}

# list_fetchedResults = exchange.fetch_my_trades(symbol=thisSymbol)
list_fetchedResults = exchange.fetchPositions(params=params)
# list_fetchedResults = exchange.fetchClosedOrders(symbol=thisSymbol)
# list_fetchedResults = exchange.fetchOrder(symbol=thisSymbol ,id='asdf') #nope
# list_fetchedResults = exchange.fetchOrders(symbol=thisSymbol)

# with open("ta\closedPNL\getOrderHistoryQ_jsonResults\getOrderHistory_result.json", 'w', encoding='utf-8') as f:
#     json.dump(list_fetchedResults, f, ensure_ascii=False, indent=4)
#     print('***file written***')
fn_jsonResultsToFile('fetchPositions', list_fetchedResults, inboundIsJSON=True, appendDateSuffix=False, sort_keys=True)


# jsonText = exchange.fetchMyTrades(symbol=thisSymbol)
# printed2 = fn_jsonResultsToFile("fetchMyTrades", jsonText, sort_keys=False)
# print("open this file for json returned: ", printed2)

# phemSymbol = fn_phemexSymbolFromTVsymbol('EGLDUSDT.P')
# print(phemSymbol)

# params = {'settle': 'USDT'}
# jsonText = exchange.fetch_positions(params=params)
# printed3 = fn_jsonResultsToFile("positions", jsonText, sort_keys=False)
# print("open this file for json returned: ", printed3)