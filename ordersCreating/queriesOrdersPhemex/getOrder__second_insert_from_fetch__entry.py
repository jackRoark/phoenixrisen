#region: import, exchange
# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
# firebase credentials when on local vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
# Initialize on your own server
# import firebase_admin
# from firebase_admin import credentials
# from firebase_admin import firestore
# # Use a service account (either via key or environmetals)
# cred = credentials.Certificate('D:/_/gitRepos/phoenixRisen/ordersCreating/keysFirestore/pid--mothers-day-firebase-adminsdk-kzuf4-26b1009db0.json')
# firebase_admin.initialize_app(cred)
# db = firestore.client()
# # ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
# ~~~~ccxt~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
import ccxt
import sys
# sys.path.append('D:/_/gitRepos/phoenixRisen/commonToAll')
sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/gcf_mothersDay')
import config
from fn_firestoreInsert import *
import datetime
import json

exchange = ccxt.phemex({
    'apiKey': config.API_KEY__PHEMEX,
    'secret': config.SECRET_KEY__PHEMEX,
    'options': {
        'defaultType': 'swap'
    }
})
#endregion

# the market order from the entry
thisCoin    = "MANA"
thisSymbol = thisCoin + "/USD:USD"
signalID = thisCoin + "_240326-2332"
thisOrderID = '1d4ba2b1-5170-4ee1-8c46-9b00775ccfaf'


order_dict = exchange.fetchOrder(thisOrderID, thisSymbol)

print()
print(order_dict.get("clientOrderId")) 
print(order_dict.get("type")) 
print(order_dict.get("id")) 
print(order_dict.get("status")) 
print(order_dict["info"].get("ordStatus")) 

json_string = json.dumps(order_dict, indent = 4, sort_keys=True) 
print(json_string)