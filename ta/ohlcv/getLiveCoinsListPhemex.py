'''from fn_phemexSymbolFromTVsymbol
MOVED to fn_liveCoins() inside of fns_misc.py
'''
import requests

  
json_phemex = requests.get("https://api.phemex.com/exchange/public/cfg/v2/products").json()

list_liveCoins = []

counter = 1
for product in json_phemex["data"]["products"]:
    symbolPhemex   = product.get("symbol")
    settleCurrency = product.get("settleCurrency")
    status         = product.get("status")   

    if (
        settleCurrency == "USD"    and
        status         == "Listed"
        ):
        counter += 1
        thisCoin = symbolPhemex.replace('USD', '')
        print(counter, thisCoin)
        list_liveCoins.append(thisCoin)



print(list_liveCoins)
