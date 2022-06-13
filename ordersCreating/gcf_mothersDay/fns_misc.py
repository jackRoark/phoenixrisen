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

def fn_phemexSymbolFromTVsymbol(tvSymbol):    
    json_phemex = requests.get("https://api.phemex.com/exchange/public/cfg/v2/products").json()
    symbolRoot = tvSymbol.replace("PERP", "").upper()
    foundSymbol = "dunnoYet"

    for product in json_phemex["data"]["products"]:
        symbolPhemex   = product.get("symbol")
        settleCurrency = product.get("settleCurrency")
        status         = product.get("status")
        if (
            settleCurrency == "USD"    and
            status         == "Listed" and
            symbolRoot in symbolPhemex
            ):
            foundSymbol = symbolPhemex
            # print(sendThisBack)
            break
            
        else:
        #     errorMessage = f'tvSymbol was {tvSymbol}; symbolRoot was {symbolRoot} and symbolPhemex was {symbolPhemex}'
        #     sendThisBack = errorMessage
        #     print(sendThisBack)
            foundSymbol = symbolPhemex

    return foundSymbol