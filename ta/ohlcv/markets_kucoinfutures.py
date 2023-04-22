# was this renamed or deleted or something because it was just htere in sublime with 
# no file to save to
# -->well the first part at least is in scratch_getContractSize.py

# see also jupyter:requests url json; phemexContstants2.py; scratch_getContractSize.py
# print phemex products json symbols to file.py

import requests
import json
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
# CCXT ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
json_ccxt = exchange.load_markets()
counter_ccxt = 1

# this lists the  symbols, xxx/yyy:zzz
# for product in json_ccxt:
#     print(product)
#     counter_ccxt += 1

responseAfterPrining = fn_jsonResultsToFile('markets_kucoinfutures', json_ccxt)
print(responseAfterPrining)
quit()



for product, details in json_ccxt.items():
    # print(product[0])
    # print(product, details, "\n\n-------------\n\n")
    ccxt_type_linear      = details['swap']
    ccxt_id               = details["id"]
    ccxt_symbol           = details["symbol"]

    phemex_symbol         = details["info"]["symbol"]
    # bools
    phemex_settleCurrency_USD = details["info"].get('settleCurrency')
    phemex_type_Perpetual     = details["info"]["type"]
    phemex_status_Listed      = details["info"]["status"]

    if (
        phemex_settleCurrency_USD == 'USD'       and 
        phemex_type_Perpetual     == 'Perpetual' and #not really needed
        phemex_status_Listed      == 'Listed'        #not really needed

        # product != ccxt_symbol or
        # ccxt_id != phemex_symbol
        ):

        print(
                f'{counter_ccxt}\n'
                f'ccxt_product: {product}, ccxt_id: {ccxt_id}, ccxt_symbol: {ccxt_symbol}\n'
                f'phemex_symbol: {phemex_symbol}'
                # f'\n'
                # f'{product}\t{phemex_symbol}'
                f'\n~~~~~~~\n'

                )
    # print(product, details["id"])

    # if '100VET' in details['id']:
	#     print(product)



    counter_ccxt += 1


print(f'^^^^^^{__file__}^^^^^^^^^^^^^^^^^^^^^^^^^^^')