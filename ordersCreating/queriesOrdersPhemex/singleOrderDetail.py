#region: import, exchange
import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/commonToAll')
import config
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

position_dict = exchange.fetchOrder("b76ff394-9e62-4b06-9536-ccfeed9d3f1c", "SNX/USD:USD")

json_string = json.dumps(position_dict, indent = 4, sort_keys=True) 

thisClientOrderID = position_dict.get("clientOrderId")
thisOrderID = position_dict.get("id")

print(thisClientOrderID)
print(thisOrderID)