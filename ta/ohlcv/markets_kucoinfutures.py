# was this renamed or deleted or something because it was just htere in sublime with 
# no file to save to
# -->well the first part at least is in scratch_getContractSize.py

# see also jupyter:requests url json; phemexContstants2.py; scratch_getContractSize.py
# print phemex products json symbols to file.py

# import datetime already called in myFunctions.py
# import requests already called in myFunctions.py
# import json     already called in myFunctions.py
import ccxt
import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/gcf_mothersDay')
import config
exchange = ccxt.kucoinfutures({
    # 'apiKey': config.API_KEY__PHEMEX,
    # 'secret': config.SECRET_KEY__PHEMEX,
    # 'options': {
    #     'defaultType': 'swap'
    # }
})

import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/commonToAll')
from myFunctions import *

#region: kucoin products directly
#### # PHEMEX ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
#### json_phemex = requests.get("https://api.phemex.com/exchange/public/cfg/v2/products").json()
#### counter1 = 1
#### counter2 = 1
#### for product in json_phemex["data"]["products"]:
####     # if product.get("type") == "Perpetual": #no-->why not?-->because also 
####     # returns "settleCurrency": "ETH" (qty=132)
####     if product.get("settleCurrency") == "USD": #qty=131 
####         symbol       = product.get("symbol")
####         contractSize = product.get("contractSize")
####         print(
####                 f'{counter2}/{counter1}: {symbol} {contractSize}'
####                 # f'{symbol}'
####             )
####         counter2 += 1
####     counter1 += 1
#### 
#### 
#### 
#### 
#### 
#### quit()
#endregion
# CCXT ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
json_ccxt = exchange.load_markets()

counter_ccxt = 1
# this lists the ccxt symbols, xxx/yyy:zzz
##   for product in json_ccxt:
##       print(product)
##       counter_ccxt += 1
##   quit()

## # write to file
## responseAfterPrining = fn_jsonResultsToFile('markets_kucoinfutures', json_ccxt)
## print(responseAfterPrining)
## quit()



for product, details in json_ccxt.items():
    ccxt_id       = details["id"]
    ccxt_symbol   = details["symbol"]
    firstOpenDate = details["info"]["firstOpenDate"]
    firstOpenDate = firstOpenDate / 1e3
    firstOpenDate = datetime.datetime.fromtimestamp(firstOpenDate).strftime('%Y.%m.%d %H:%M')

    turnoverOf24h = details["info"].get('turnoverOf24h')
    volumeOf24h   = details["info"]["volumeOf24h"]

    print(
            f'{counter_ccxt}) ccxt_product: {product}, ccxt_id: {ccxt_id}, ccxt_firstOpenDatesymbol: {firstOpenDate}'
        )
    counter_ccxt += 1
    # quit()

print(f'^^^^^^{__file__}^^^^^^^^^^^^^^^^^^^^^^^^^^^')