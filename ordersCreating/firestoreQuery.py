import pprint
pp = pprint.PrettyPrinter(indent=4, width=80, depth=None, 
                        stream=None, compact=False, 
                        sort_dicts=True,)
import json
# Initialize on your own server
import firebase_admin
from firebase_admin import credentials
from firebase_admin import firestore
# Use a service account
cred = credentials.Certificate('D:/_/gitRepos/phoenixRisen/ordersCreating/keysFirestore/pid--mothers-day-firebase-adminsdk-kzuf4-26b1009db0.json')
firebase_admin.initialize_app(cred)
db = firestore.client()
# ~~~~~~~~

select1 = False # signals
select2 = False #order response
select3 = True #both 

if select1:
    results = db.collection("signals").order_by("thisTimeBarClose", direction=firestore.Query.DESCENDING).limit(1).stream()
    for result in results:
        # price_tp_L = result.get("bandUpper")
        # price_sl_L = result.get("bandLower")

        # trendSignal = result.get("m_sr")
        # direction = "long" if "long" in trendSignal.casefold() else "short"

        # spacetime = result.get("thisTimeBarClose")
        
        # passed = True if "passed" in trendSignal else False
        # if passed:
        #     print(f'{spacetime} TP:{price_tp_L}/SL:{price_sl_L}/coin:{ticker}/side:{direction}({trendSignal})')
        # # the whole thing:
        # print("<BR>")x

        print(result)#this is an object, so do this:
        dict_signal = result.to_dict() 
        # print(dict_signal)
        json_signal = json.dumps(dict_signal, indent = 4) 
        print(json_signal)
elif select2:
    results = db.collection("ordersCreated").order_by("lastTradeTimestamp", direction=firestore.Query.DESCENDING).limit(2).stream()
    for result in results:
        oc_signal = result.to_dict() 
        json_oc = json.dumps(oc_signal, indent = 4, sort_keys=True) 
        print(json_oc)
elif select3:
    resultsS = db.collection("signals").order_by("thisTimeBarClose", direction=firestore.Query.DESCENDING).limit(5).stream()
    resultsO = db.collection("ordersCreated").order_by("lastTradeTimestamp", direction=firestore.Query.DESCENDING).limit(2).stream()
    for result in resultsO:
        # get the signal for this oc
        oc_signal = result.to_dict() 
        json_oc = json.dumps(oc_signal, indent = 4, sort_keys=True) 
        print(json_oc)
else:
    print("nothing happened") 
