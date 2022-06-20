# functions used in live~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

# in file calling this, insert:
# import sys
# sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/gcf_mothersDay')
# from fns_misc import *
# or just above line if in same dir
import requests

# from phemex_constants_products_ccxt_markets.py; pass in tradingview symbol to
# get phemex symbol, which is sometimes prefixed with a "u":  
# 100JASMYUSDPERP --> u100JASMYUSD
# note that this also works with just "coin" and lowercase
# 100JASMY --> u100JASMYUSD
# dot --> DOTUSD
# eth --> ETHUSD
# btc --> uBTCUSD
# nft --> u1000000NFTUSD

def fn_phemexSymbolFromTVsymbol(tvSymbol, andMargins=False):    
    json_phemex = requests.get("https://api.phemex.com/exchange/public/cfg/v2/products").json()
    symbolRoot = tvSymbol.replace("PERP", "").upper()
    foundSymbol = "dunnoYet"

    for product in json_phemex["data"]["products"]:
        symbolPhemex   = product.get("symbol")
        settleCurrency = product.get("settleCurrency")
        status         = product.get("status")
        # initialMargin     = risklimit['riskLimits'][0].get('initialMargin')
        # maintenanceMargin = risklimit['riskLimits'][0].get('maintenanceMargin')

        if (
            settleCurrency == "USD"    and
            status         == "Listed" and
            symbolRoot in symbolPhemex
            ):
            foundSymbol = symbolPhemex 
            
            # once you find it, stop looking, otherwise the var will be overwritten
            break
            
        else:

            foundSymbol = f'{symbolRoot} not found!'

    return foundSymbol

# get initialMargin and maintenanceMargin which is used in liq and lev formulas
def fn_intialAndMaintMargin(symbol):
    json_phemex = requests.get("https://api.phemex.com/exchange/public/cfg/v2/products").json()
    risklimitS = json_phemex["data"]['riskLimits']
    counter = 0

    for risklimit in risklimitS:
        if risklimit.get('symbol') == symbol:
            symbol            = risklimit.get('symbol')
            initialMargin     = risklimit['riskLimits'][0].get('initialMargin')
            maintenanceMargin = risklimit['riskLimits'][0].get('maintenanceMargin')
            dict_intialAndMaintMargin  = (
                                         f'{{'
                                         f'"symbol":"{symbol}",'
                                         f'"initialMargin":"{initialMargin}",'
                                         f'"maintenanceMargin":"{maintenanceMargin}"'
                                         f'}}'
                                         )
            break
        else:
            dict_intialAndMaintMargin = f"{counter}.) {symbol} didn't return jack shit"
        counter += 1

    return dict_intialAndMaintMargin
    
# from scratch_getContractSize.py (originally in myFunctions.py)
def fn_contractSize(coin):
    json_phemex = requests.get("https://api.phemex.com/exchange/public/cfg/v2/products").json()

    for product in json_phemex["data"]["products"]:
        if (
            coin.upper() in product.get("symbol")  and
            product.get("settleCurrency") == "USD"
           ):
            contractSize = product.get("contractSize")
    return contractSize 