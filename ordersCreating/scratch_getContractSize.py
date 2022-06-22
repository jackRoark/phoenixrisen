import json
import requests

json_phemex = requests.get("https://api.phemex.com/exchange/public/cfg/v2/products").json()

# |||||||||||||||||||||||||||||
thisCoin = "dot"


counter = 1
for product in json_phemex["data"]["products"]:
    if product.get("type") == "Perpetual":
    # if product.get("contractUnderlyingAssets") == thisCoin.upper():
        contractSize = product.get("contractSize")
        symbol       = product.get("symbol")

        print(
                f'{counter}: {symbol} {contractSize} {type(contractSize)}'
            )

    counter += 1



# avgPrice = (cumValueEv/cumQty)/contractSize