# all the responses from the "ordersCreated" collection

import firebase_admin, json
from firebase_admin import credentials
from firebase_admin import firestore
cred = credentials.Certificate('D:/_/gitRepos/phoenixRisen/ordersCreating/keysFirestore/pid--mothers-day-firebase-adminsdk-kzuf4-26b1009db0.json')
firebase_admin.initialize_app(cred)
db = firestore.client()

print(__file__)

ocResponses = db.collection("ordersCreated") \
        .order_by('info.actionTimeNs', direction=firestore.Query.DESCENDING) \
        .limit(30) \
        .get()

counter = 1
for ocResponse in ocResponses:
    print(counter, ocResponse.id)
    print("    ", ocResponse.get("clientOrderId")) 
    print("    ", ocResponse.get("side"), ocResponse.get("type"), ocResponse.get("price")) 
    print("    ", ocResponse.get("id")) 
    print("    ", ocResponse.get("status"), "phemex:", ocResponse.get("info").get("ordStatus")) 
    print(" ")
    counter +=1
