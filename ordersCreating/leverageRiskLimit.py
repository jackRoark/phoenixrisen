# get/set leverage/risklimit, but was also using just to show all the leverages
# not used in live
# ccxt has no set_risklimit
# from leverage.py, leveragesGet.py
import requests
import json
import config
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

json_phemex = requests.get("https://api.phemex.com/exchange/public/cfg/v2/products").json()
counter = 1
justOne    = True
thisCoin   = 'eth'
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
            thisLeverage = 18 # whatever. it will be overwritten wtih next line
            params = {"leverage": 18}
            # thisSymbol   = fn_phemexSymbolFromTVsymbol(thisCoin)
            thisLeverageResponse = exchange.setLeverage(thisLeverage, thisSymbol, params)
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

