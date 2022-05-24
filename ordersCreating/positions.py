#region: foo
import ccxt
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
# markets = exchange.load_markets()
symbol = 'XRP/USD:USD'
# positions_QQQQ = exchange.fetch_positions()
# positions_list = exchange.fetchOpenOrders("SNX/USD:USD")
positions_list = exchange.fetchClosedOrders(symbol)


# for position in positions:        # price_tp_L = result.get("bandUpper")
# json_string = json.dumps(positions_list, indent = 4, sort_keys=True) 
# json_signal = json.dump(positions, indent = 4, sort_keys=True) 

# print(json_string)
# print(position_dict.get("clientOrderId"))
counter = 1
for position in positions_list:
    # print just some...
    print(
          f'{counter}                                                 \n'
          f'orderType  : {position["info"].get("orderType")}          \n' 
          f'ordStatus  : {position["info"].get("ordStatus")}          \n' 
          f'statusCcxt : {position.get("status")}                     \n' 
          f'closedPnlEv: {position["info"].get("closedPnlEv")}        \n' 
          f'priceEp    : {position["info"].get("priceEp")}        \n' 
          f'cumValueEv : {position["info"].get("cumValueEv")}        \n' 
          f'stopLossEp : {position["info"].get("stopLossEp")}        \n' 
          f'side       : {position["info"].get("side")}        \n' 
          f'type       : {position["info"].get("type")}               \n' 
          )  
    # ...or print the whole json          
    # json_string = json.dumps(position, indent = 4, sort_keys=True) 
    # print(json_string)
    counter += 1