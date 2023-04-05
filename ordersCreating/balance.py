# this was used for prelim work for fn_contractQty
# fn_contractQty (how many oms can we trading with 3%) needs
# eventually, code traveled through:
# balance.py, scratch_getContractSize.py, scratch__fn_contractQty.py, 
#     fns_misc.py/fn_contractQty

import ccxt
import json
from gcf_mothersDay import config  
import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/gcf_mothersDay')
from fns_misc import *

exchange = ccxt.phemex({
    'apiKey': config.API_KEY__PHEMEX,
    'secret': config.SECRET_KEY__PHEMEX,
    'options': {
        'defaultType': 'swap',
        'enableRateLimit': True,
        'verbose': True
    }
})

markets = exchange.load_markets()

coin = 'linkusdt'

symbol_ccxt   = coin.upper() + "/USD:USD"
symbol_phemex = fn_phemexSymbolFromTVsymbol(coin)

type   = "market"
side   =  "buy"
# amount = contractSizeMin
amount = 1
price  = None
# params = {"type":"swap","code":"USD"}
params = {"code":"USDT"}
leverage = 18 #round(leverageMax)
# print(symbol_ccxt, type, side, amount, price, params, leverage )

# thisLeverageResponse = exchange.set_leverage(leverage, symbol_ccxt, params)
# print("thisLeverageResponse: ", thisLeverageResponse)
# quit()


# createOrder (symbol_ccxt, type, side, amount, price = undefined, params = params)
# thisOrderResponse = exchange.createOrder (symbol_ccxt, type, side, amount)
# print("thisOrderResponse: ", thisOrderResponse)

# openOrders = exchange.fetchOpenOrders(symbol_ccxt)
# openOrders = exchange.fetchOrders(symbol_ccxt)
balance = exchange.fetchBalance(params)
# print(balance)

import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/commonToAll')
from myFunctions import *
# printed1 = fn_jsonResultsToFile("balance", balance, True, False, False)
# print("printed:: balance: ", printed1)

balanceFree  = balance['USDT'].get('free')
balanceUsed  = balance['USDT'].get('used')
balanceTotal = balance['USDT'].get('total')
print(
    f'free : {balanceFree }\n'
    f'used : {balanceUsed }\n'
    f'total: {balanceTotal}\n'
    )
quit()



thisTicker = exchange.fetchTicker(symbol_phemex)    
print(thisTicker.get('ask'))


# printed2 = fn_jsonResultsToFile("thisTicker", thisTicker, True, False, False)
# print("printed:: thisTicker: ", printed2)

maxLeverage = fn_intialAndMaintMargin(symbol_phemex).get('maxLeverage')
print(maxLeverage)