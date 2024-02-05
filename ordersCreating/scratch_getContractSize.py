# this was used for prelim work for fn_contractQty
# fn_contractQty (how many oms can we trading with 3%) needs
# eventually, code traveled through:
# balance.py, scratch_getContractSize.py, scratch__fn_contractQty.py, 
#     fns_misc.py/fn_contractQty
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
# above is now fn_contractSize(phemexSymbol) in fns_misc.py


# avgPrice = (cumValueEv/cumQty)/contractSize

#~#  the contract size is the least number of coins you can buy, iow, the om
#~# 
#~#  for example for SFPUSD:
#~#  contractSize = 10.0
#~#  price (ask) = 0.3624
#~#  so min you can buy is 3.62 (10 *  $0.3624 )
#~# 
#~#  but with 20x leverage, 
#~#  you only need to come up with $0.18 ($3.62/20)
#~# 
#~#  so if you want to buy 3% of your account's worth, and account is at $1,000
#~#  3% of $1,000 = $30
#    $30 * 20x = $600
#    $600*1.000750 / $3.62 per contract = 165.745856 
#    floor(165.745856) = 165 contracts



#~#  $30/3.62=8.287 contracts can buy
#~#  8.287/0.18 = 46.0388 contracts can by with leverage
#~#  floor(46.0388) = 46, so buying 46 contracts with 20x leverage costs me 
#~#  8.28 (46*0.18)
#~#  and I'm buy $165.6 worth (8.28*20)->what?-->isn't it 165.6/3.62, then?

taker, 0.06% (0.0006)

maker, 0.01% (0.0001)