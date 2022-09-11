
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
# exchange.load_markets()

# fetchAcc = exchange.fetchAccounts()
# print(fetchAcc)
# print(exchange.fetch_used_balance())
# print(exchange.has['fetchMyTrades'])

# print(fn_phemexSymbolFromTVsymbol('aave'))
# thisSymbol = fn_phemexSymbolFromTVsymbol('gal')
# print(exchange.fetch_my_trades(symbol=thisSymbol))




# jsonText = exchange.fetchMyTrades(symbol=thisSymbol)
# printed2 = fn_jsonResultsToFile("fetchMyTrades", jsonText, sort_keys=False)
# print("open this file for json returned: ", printed2)
phemSymbol = fn_phemexSymbolFromTVsymbol('ren')
print(phemSymbol)
print(fn_positionAlreadyOpen(phemSymbol))