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


# markets = exchange.load_markets()

# positions = exchange.fetch_positions()
position_dict = exchange.fetchOrder("b76ff394-9e62-4b06-9536-ccfeed9d3f1c", "SNX/USD:USD")
# positions_list = exchange.fetchOpenOrders("SNX/USD:USD")
# positions_list = exchange.fetchClosedOrders("SNX/USD:USD")

# symbol = 'XRP/USD:USD'
# market = exchange.market(symbol)
# indexed = exchange.index_by(positions, 'future')
# position = exchange.safe_value(indexed, market['id'])

# pprint(position)

# for position in positions:        # price_tp_L = result.get("bandUpper")
json_signal = json.dumps(position_dict, indent = 4, sort_keys=True) 
# json_signal = json.dump(positions, indent = 4, sort_keys=True) 

print(json_signal)
print(position_dict.get("clientOrderId"))
# for position in positions_list:

#     print(f'clientOrderId: {position.get("clientOrderId")}\n'  \
#         f'id    : {position.get("id")}           \n'  \
#         f'side  : {position.get("side")}           \n'  \
#         f'price : {position.get("price")}        \n'  \
#         f'status: {position.get("status")}        \n'  \
#         f'type  : {position.get("type")}        \n'  \
# )