import json

with open('D:/_/gitRepos/partTimeLarry/55-CCXT - Crypto Trading/supertrend-bot2/morePhemexOrderStuff/phemexInstruments.json') as f:
    jsonFileData = f.read()

json_phemex = json.loads(jsonFileData)

jsonString = json.dumps(json_phemex, indent=4)
print(jsonString)


\ABORTED