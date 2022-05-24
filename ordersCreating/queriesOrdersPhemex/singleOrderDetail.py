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

thisCoin    = "SOL"
thisOrderID = "4cd23249-1c78-449b-ae50-d2d0e557ca5c"

thisSymbol = thisCoin + "/USD:USD"

position_dict = exchange.fetchOrder(thisOrderID, thisSymbol)

print("    ", position_dict.get("clientOrderId")) 
print("    ", position_dict.get("type")) 
print("    ", position_dict.get("id")) 
print("    ", position_dict.get("status")) 
print("     phem's ordStatus: ", position_dict["info"].get("ordStatus")) 

json_string = json.dumps(position_dict, indent = 4, sort_keys=True) 
print(json_string)