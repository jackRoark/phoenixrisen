# all the responses from the "ordersCreated" collection for a specific coin

import firebase_admin, json
from firebase_admin import credentials
from firebase_admin import firestore
cred = credentials.Certificate('D:/_/gitRepos/phoenixRisen/ordersCreating/keysFirestore/pid--mothers-day-firebase-adminsdk-kzuf4-26b1009db0.json')
firebase_admin.initialize_app(cred)
db = firestore.client()

print(__file__)

thisCoin = "NEAR"
thisSymbol = thisCoin + "USD"

# @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@#######################################
# DEP ordering by actionTimeNs is useless if you've done subsequent updates on the same orderID
ocResponses = db.collection("ordersCreated") \
        .where('info.symbol', '==', thisSymbol) \
        .order_by('info.actionTimeNs', direction=firestore.Query.DESCENDING) \
        .limit(50) \
        .get()

counter = 1
for ocResponse in ocResponses:
    print(counter, ocResponse.id)
    print("    ", ocResponse.get("clientOrderId")) 
    print("    ", ocResponse.get("datetime")) 
    print("    ", ocResponse.get("type")) 
    print("    ", ocResponse.get("id")) 
    print("    ", ocResponse.get("status")) 
    print("    ", ocResponse.get("info").get("ordStatus")) 
    theJson = ocResponse.to_dict()
    print("    ", ocResponse.get('aa_signalID'    ))if 'aa_signalID'     in theJson else print("     'aa_signalID'     not found") 
    print("    ", ocResponse.get('aa_comingFrom'  ))if 'aa_comingFrom'   in theJson else print("     'aa_comingFrom'   not found") 
    print("    ", ocResponse.get('aa_spacetimeUTC'))if 'aa_spacetimeUTC' in theJson else print("     'aa_spacetimeUTC' not found") 

    counter +=1