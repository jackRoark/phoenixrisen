#region: foo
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

symbol = 'ADA/USD:USD'

signalID = "ADA_220515-2302"

# returns BOTH the stop and the limit
openOrders_list = exchange.fetchOpenOrders(symbol)
# print(type(openOrders))

counter = 1
for openOrder in openOrders_list:
        
    print(\
        f'{counter}'\
        f'clientOrderId: {openOrder.get("clientOrderId")}\n'  \
        f'id    : {openOrder.get("id")}           \n'  \
        # f'side  : {openOrder.get("side")}           \n'  \
        f'price : {openOrder.get("datetime")}        \n'  \
        f'status: {openOrder.get("status")}        \n'  \
        f'type  : {openOrder.get("type")}        \n'  \
    )
    # print(counter, openOrder)
    
    # openOrder_formatted = json.dumps(openOrder, indent = 4, sort_keys=True, default=str) # see SO 11875770 
    # print(counter, openOrder_formatted)

    counter +=1

    if "stop" in openOrder.get("type").casefold(): #uppercase, casefold() not working
        # insert the response
        # fn_firestoreInsert_response(openOrder)

        # update the clientOrderId since stop doesn't have it!
        # oldClientOrderID = openOrder.get("id")
        # newClientOrderID = "scnd_actveCond_sl" + "_" + signalID
        # fn_firestoreInsert_updateClientOrderID(oldClientOrderID, newClientOrderID)
        # message = "stop inserted/updated"
        fn_fi_responsePlusMerge3fields(openOrder, signalID, "scnd_actveCond_sl")
        
        message = "stop inserted, merges added"
        print(message)

    elif "limit" in openOrder.get("type").casefold():
        # fn_firestoreInsert_response(openOrder)
        fn_fi_responsePlusMerge3fields(openOrder, signalID, "scnd_actveCond_tp")
        message = "limit inserted, merges added"
        # message = "skipping limit while testing stop"
        print(message)

    else:
        message = "neither stop nor limit!"
        print(message)

    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

