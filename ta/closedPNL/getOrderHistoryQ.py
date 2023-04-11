# see also: 
# ordersCreating\queriesOrdersPhemex\openOrdersPositions.py
import ccxt
import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/gcf_mothersDay')
sys.path.append('D:/_/gitRepos/phoenixRisen/commonToAll')
from myFunctions import *
from fns_ccxt import *
import config
from fns_misc import *
exchange = ccxt.phemex({
    'apiKey': config.API_KEY__PHEMEX,
    'secret': config.SECRET_KEY__PHEMEX,
    'options': {
        'defaultType': 'swap'
    }
})
exchange.load_markets()

# fetchAcc = exchange.fetchAccounts()
# print(fetchAcc)
# print(exchange.fetch_used_balance())
print("exchange.has['fetchMyTrades']", exchange.has['fetchMyTrades'])
print("exchange.has['fetchPositions']", exchange.has['fetchPositions'])
print("exchange.has['fetchPosition']", exchange.has['fetchPosition'])

# print(fn_phemexSymbolFromTVsymbol('aave'))
thisSymbol = fn_phemexSymbolFromTVsymbol('sushi')
# print(exchange.fetch_my_trades(symbol=thisSymbol))




# jsonText = exchange.fetchMyTrades(symbol=thisSymbol)
# printed2 = fn_jsonResultsToFile("fetchMyTrades", jsonText, sort_keys=False)
# print("open this file for json returned: ", printed2)

# phemSymbol = fn_phemexSymbolFromTVsymbol('EGLDUSDT.P')
# print(phemSymbol)

# params = {'settle': 'USDT'}
# jsonText = exchange.fetch_positions(params=params)
# printed3 = fn_jsonResultsToFile("positions", jsonText, sort_keys=False)
# print("open this file for json returned: ", printed3)