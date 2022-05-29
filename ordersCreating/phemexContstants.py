# this is from 
# https://api.phemex.com/public/products

import json
from pprint import pprint

with open('D:/_/gitRepos/partTimeLarry/55-CCXT - Crypto Trading/supertrend-bot2/morePhemexOrderStuff/phemexInstruments.json') as f:
    jsonFileData = f.read()

json_phemex = json.loads(jsonFileData)

# pprint(json_phemex)
# contractSizeMin
# precision
# tickSize
# risk limit
# leverage
# scale        

jsonString = json.dumps(json_phemex, indent=4)
print(jsonString)