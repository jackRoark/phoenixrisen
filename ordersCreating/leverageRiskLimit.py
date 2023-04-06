# get/set leverage/risklimit, but was also using just to show all the leverages
# not used in live
# ccxt has no set_risklimit
# from leverage.py, leveragesGet.py
import requests
import json
from gcf_mothersDay import config  
import ccxt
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
# leverage, always set to cross max first```````````````````````````````````````````````````````````````````````````
symbol = 'EGLDUSDT'
tv_ticker = 'DOGEUSDT.P'
symbol = fn_phemexSymbolFromTVsymbol(tv_ticker)

setThisLev = 7 # whatever. it will be overwritten with the next line
# params = {"leverage": 0} # 0 = cross @ max\=
# params = {"marginMode": 'cross'} # 0 = cross @ max\=
# thisLeverageResponse = exchange.setLeverage(setThisLev, symbol, params)
# print(thisLeverageResponse)
# quit()

# marginMode = 'cross'
# symbol = 'SUSHI/USDT:USDT'
# params = {"marginMode": 'isolated'} # 0 = cross @ max\=
# this_setMarginModeResponse = exchange.setMarginMode(marginMode=marginMode, symbol=symbol, params=params)
# print(this_setMarginModeResponse)

print(f'symbol:::{symbol} ')
this_setPositionModeResponse = exchange.set_position_mode(False, symbol)
print('this_setPositionModeResponse:::', this_setPositionModeResponse)

this_set_leverageResponse = exchange.set_leverage(leverage=setThisLev, symbol=symbol)
print('this_set_leverageResponse:::', this_set_leverageResponse)

quit()
json_phemex = requests.get("https://api.phemex.com/exchange/public/cfg/v2/products").json()
counter = 1
justOne    = True
thisCoin   = 'link'
thisSymbol = fn_phemexSymbolFromTVsymbol(thisCoin)

# for product in json_phemex["data"]["products"]:
    # if product.get("settleCurrency") == "USD":
    #     symbol       = product.get("symbol")
risklimitS = json_phemex["data"]['riskLimits']

for risklimit in risklimitS:
    # break
    symbol            = risklimit.get('symbol')
    initialMargin     = risklimit['riskLimits'][0].get('initialMargin')
    maintenanceMargin = risklimit['riskLimits'][0].get('maintenanceMargin')
    maxLeverage = 1/(float(initialMargin.replace("%",""))/100) 

    # just one```````````````````````````````````````````````````````````
    if justOne:
        if risklimit.get('symbol') == thisSymbol:
            print(f'{counter}.) {symbol}, {initialMargin}/{maintenanceMargin}, maxLev: {maxLeverage}')
            
            # now change it===========================================
            thisLeverage = 77 # whatever. it will be overwritten wtih next line
            # see: https://github.com/phemex/phemex-api-docs/blob/master/Public-Contract-API-en.md#marginModeAndLeverage
            params = {"leverage": 0}# "symbol": thisSymbol, , "leverageEr": 700000000
            # thisSymbol   = fn_phemexSymbolFromTVsymbol(thisCoin)
            thisLeverageResponse = exchange.setLeverage(thisLeverage, thisSymbol, params) # "leverage" here overrides
            print("thisLeverageResponse: ", thisLeverageResponse)
    
    # all```````````````````````````````````````````````````````````
    else:
        print(f'{counter}.) {symbol}, {initialMargin}/{maintenanceMargin}; max lev:{maxLeverage}')
        if initialMargin != '5.0%' or maintenanceMargin != '1.0%':
            print('^^^^^^^^^^^^^^^^^^^^^@L@^^^^^^^^^^^^^^^^^^^')
        
        # if counter == 5:
        #     break


    counter += 1

# quit()
# for symbolName in json_markets.keys():

