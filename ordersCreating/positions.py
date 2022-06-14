#region: foo
import ccxt
import config
import json
import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/commonToAll')
from myFunctions import *
exchange = ccxt.phemex({
    'apiKey': config.API_KEY__PHEMEX,
    'secret': config.SECRET_KEY__PHEMEX,
    'options': {
        'defaultType': 'swap'
    }
})
#endregion
# markets = exchange.load_markets()
symbol = 'XRP/USD:USD'
positions_QQQQ = exchange.fetch_positions()
# positions_list = exchange.fetchOpenOrders("SNX/USD:USD")
positions_list = exchange.fetchClosedOrders(symbol)

# fileThatPrinted = fn_jsonResultsToFile("openPositions", positions_QQQQ, inboundIsJSON=True, appendDateSuffix=True, sort_keys=False)
# print("fileThatPrinted: ", fileThatPrinted)
# quit()


# for position in positions:        # price_tp_L = result.get("bandUpper")
# json_string = json.dumps(positions_list, indent = 4, sort_keys=True) 
# json_signal = json.dump(positions, indent = 4, sort_keys=True) 

# print(json_string)
# print(position_dict.get("clientOrderId"))
counter = 1
for position in positions_QQQQ:
    if position.get("contracts") > 0:
    # if float(position["info"].get("liquidationPrice")) > 0:
        # print just some...
        print(
            f'{counter}                                                 \n'
            f'leverage        : {position["info"].get("leverage")}          \n' 
            f'symbol          : {position["info"].get("symbol")}          \n' 
            f'riskLimit       : {position["info"].get("riskLimit")}        \n' 
            f'initMarginReq   : {position["info"].get("initMarginReq")}          \n' 
            f'maintMarginReq  : {position["info"].get("maintMarginReq")}                     \n' 
            f'liquidationPrice: {position["info"].get("liquidationPrice")}        \n' 
            )  
        if position["info"].get("riskLimit") != "500000.00000000":
            print("look at the risklimit from above!")
        # ...or print the whole json          
        # json_string = json.dumps(position, indent = 4, sort_keys=True) 
        # print(json_string)
        counter += 1


print(f'^^^^^^'{__file__}'^^^^^^^^^^^^^^^^^^^^^^^^^^^')