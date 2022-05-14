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

thisCoin    = "SNX"
thisOrderID = "5414f9b0-4cff-4a6c-b1ef-a54dbd7ff775"

thisSymbol = thisCoin + "/USD:USD"

position_dict = exchange.fetchOrder(thisOrderID, thisSymbol)
json_string = json.dumps(position_dict, indent = 4, sort_keys=True) 

print("    ", position_dict.get("clientOrderId")) 
print("    ", position_dict.get("type")) 
print("    ", position_dict.get("id")) 
print("    ", position_dict.get("status")) 
print("     phem: ", position_dict["info"].get("ordStatus")) 

print(json_string)