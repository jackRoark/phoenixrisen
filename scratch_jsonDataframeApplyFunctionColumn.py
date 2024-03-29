import pandas as pd

## # df_jsonFile = pd.read_json('D:\_\gitRepos\phoenixRisen\jsonReturned\json_orderHistory.json')
## df_jsonFile = pd.read_json('D:\_\gitRepos\phoenixRisen\jsonReturned\\fetchMyTrades.json')
## 
## df_jsonFile.to_csv('D:/_/gitRepos/phoenixRisen/ta/f_write/trades240325.csv')
## # print(df_jsonFile)

import json

from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[0] / 'commonToAll'))
from myFunctions import *

with open('D:\_\gitRepos\phoenixRisen\jsonReturned\\fetchMyTrades.json') as f:
    jsonFileData = f.read()

list_phemex = json.loads(jsonFileData)

# print(list_phemex)
list_justInfo = []
for infoKey in list_phemex:
    list_justInfo.append(
        infoKey['info']
    )
# print(list_justInfo)

df_trades = pd.DataFrame(list_justInfo)

df_fixed = df_trades.apply(lambda x: fn_epochIso(x) if x.name == 'createdAt' else x)


# df_jsonFile.to_csv('D:/_/gitRepos/phoenixRisen/ta/f_write/trades240325.csv')
# print(df_fixed.createdAt)
# df_fixed.to_csv('data.txt')

df_trades['createdAt'] = df_trades['createdAt'].apply(fn_epochIso)
print(df_trades)