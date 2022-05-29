import json

with open("D:/_/gitRepos/phoenixRisen/jsonReturned/exchange-public-cfg-v2-products_220528_1728.json") as f:
    jsonFileData = f.read()

json_phemex = json.loads(jsonFileData)

# jsonString = json.dumps(json_phemex, indent=4)
# print(jsonString)


# |||||||||||||||||||||||||||||
thisCoin = "dot"


counter = 1
for product in json_phemex["data"]["products"]:
    # if product.get("type") == "Perpetual":
    if product.get("contractUnderlyingAssets") == thisCoin.upper():
        contractSize = product.get("contractSize")
        symbol       = product.get("symbol")

        print(
                f'{counter}: {symbol} {contractSize}'
            )

    counter += 1



# avgPrice = (cumValueEv/cumQty)/contractSize