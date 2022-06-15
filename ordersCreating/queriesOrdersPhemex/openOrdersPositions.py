#region: import, exchange
import ccxt
import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/commonToAll')
import config
import json
from myFunctions import *

exchange = ccxt.phemex({
    'apiKey': config.API_KEY__PHEMEX,
    'secret': config.SECRET_KEY__PHEMEX,
    'options': {
        'defaultType': 'swap'
    }
})
# ~~~~~~~~
print(__file__)
#endregion

# positions_list = exchange.fetch_positions("SNX/USD:USD")
positions = exchange.fetch_positions()
# print(type(positions))

counter = 1
openPositions_list = []
for position in positions:
#region: foo
    # print("~~~~~~~~~~~~~~~~~~~~~~~~~", counter)        
    # print(f'clientOrderId: {position.get("clientOrderId")}\n'  \
    #     f'symbol    : {position.get("symbol")}           \n'  \
    #     f'datetime  : {position.get("datetime")}           \n'  \
    #     f'isolated : {position.get("isolated")}        \n'  \
    #     f'contracts: {position.get("contracts")}        \n'  \
    #     f'contractSize  : {position.get("contractSize")}        \n'  \
    #     f'entryPrice  : {position.get("entryPrice")}        \n'  \
    #     f'leverage  : {position.get("leverage")}        \n'  \
    #     f'unrealizedPnl  : {position.get("unrealizedPnl")}        \n'  \
    #     f'liquidationPrice  : {position.get("liquidationPrice")}        \n'  \
    #     f'marginMode  : {position.get("marginMode")}        \n'  \
    #     f'percentage  : {position.get("percentage")}        \n'  \
    # )

    # ~~~~
#endregion

    # apparently, these are the last 30 positions so get open ones only with:
    if position.get("contracts") > 0:
        # print(                           \
        #     f'{counter} {position.get("symbol")}           \n'  \
        #     f'contracts: {position.get("contracts")}        \n'  \
        #     f'entryPrice  : {position.get("entryPrice")}        \n'  \

        # )
        # print(json.dumps(position, indent=4, sort_keys=True))

        counter = counter + 1

        openPositions_list.append(position.get("symbol"))
openPositions_list.sort() 
# this performs the action of sorting it. it doesn't modify the variable's 
# display, so you can use it like this: print(openPositions_list.sort() because 
# that equals None)
print("len: ", len(openPositions_list))
print(openPositions_list)


for ccxtSymbol in openPositions_list:
    thisCoin = ccxtSymbol.split("/")[0]
    thisContractSize = fn_contractSize(thisCoin)
    print(f'{thisCoin}, {thisContractSize}')











print(f'^^^^^^{__file__}^^^^^^^^^^^^^^^^^^^^^^^^^^^')