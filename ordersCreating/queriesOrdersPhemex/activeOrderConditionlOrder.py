#region: import, exchange
import ccxt
import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/commonToAll')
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

symbol = 'WAVES/USD:USD'
symbol = None

openOrders = exchange.fetchOpenOrders(symbol)
print(type(openOrders))

for openOrder in openOrders:
        
    print(f'clientOrderId: {openOrder.get("clientOrderId")}\n'  \
        f'id    : {openOrder.get("id")}           \n'  \
        f'side  : {openOrder.get("side")}           \n'  \
        f'price : {openOrder.get("price")}        \n'  \
        f'status: {openOrder.get("status")}        \n'  \
        f'type  : {openOrder.get("type")}        \n'  \
    )