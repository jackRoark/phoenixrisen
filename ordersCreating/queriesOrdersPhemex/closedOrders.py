# not to be confused with CLosed Positions which doesn't exist
# gets 20 individual order responses with one of the following statuses:
# Filled Deactivated Canceled Rejected
# has cumValueEv priceEp closedPnlEv but I don't know if I'm gonna need this 
# yet-->yes, but getting it at signals_aa.py
# https://github.com/phemex/phemex-api-docs/blob/master/Public-Contract-API-en.md#queryorder
# from positions.py
#region: import,exchange
import ccxt
import sys
# sys.path.append('D:/_/gitRepos/phoenixRisen/commonToAll')
sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/gcf_mothersDay')
import config
import json

exchange = ccxt.phemex({
    'apiKey': config.API_KEY__PHEMEX,
    'secret': config.SECRET_KEY__PHEMEX,
    'options': {
        'defaultType': 'swap'
    }
})
#endregion

symbol = 'SUSHI/USD:USD'

positions_list = exchange.fetchClosedOrders(symbol)
print(len(positions_list))
counter = 1
for position in positions_list:
    # print just some...
    print(
          f'{counter}                                                 \n'
          f'orderType  : {position["info"].get("orderType")}          \n' 
          f'ordStatus  : {position["info"].get("ordStatus")}          \n' 
          f'orderID  : {position["info"].get("orderID")}          \n' 
        #   f'status/type ccxt : {position.get("status")}/{position.get("type")} \n' 
          f'closedPnlEv/10000: {int(position["info"].get("closedPnlEv"))/10000}        \n' 
        #   f'priceEp    : {int(position["info"].get("priceEp"))/10000}        \n' 
          f'cumValueEv/10000: {int(position["info"].get("cumValueEv"))/10000}        \n' 
        #   f'side       : {position["info"].get("side")}        \n' 
          )  
    # ...or print the whole json          
    json_string = json.dumps(position, indent = 4, sort_keys=True) 
    print(json_string)
    counter += 1

