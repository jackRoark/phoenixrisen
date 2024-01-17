import json

with open('D:\\_\\gitRepos\\phoenixRisen\\jsonReturned\\fetchPositions.json') as f:
    jsonFileData = f.read()

dict_positions = json.loads(jsonFileData)

# jsonString = json.dumps(json_phemex, indent=4)
# print(json_phemex[0]['info'].get('accountID'))
for position in dict_positions:
    # print(position.get('contracts'))
    if position['contracts'] == 0:
        realizedPNL   = position['info'].get('curTermRealisedPnlRv')
        unrealizedPNL = position['unrealizedPnl']
        print(f'realizedPNL::{float(realizedPNL):.6f} unrealized::{unrealizedPNL}')

