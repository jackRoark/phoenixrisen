# all the responses from the "ordersCreated" collection for a specific coin

import firebase_admin, json
from firebase_admin import credentials
from firebase_admin import firestore
cred = credentials.Certificate('D:/_/gitRepos/phoenixRisen/ordersCreating/keysFirestore/pid--mothers-day-firebase-adminsdk-kzuf4-26b1009db0.json')
firebase_admin.initialize_app(cred)
db = firestore.client()

print(__file__)

# thisCoin = "WAVES"
# thisSymbol = thisCoin + "USD"
thisID = "1f794eb2-8c9d-4d6f-a37d-efd76d490e7f"

ocResponses_docs = db.collection("ordersCreated") \
        .where('info.orderID', '==', thisID) \
        .limit(50) \
        .get()

counter = 1
for ocResponse_doc in ocResponses_docs:
    print(counter, ocResponse_doc.id)

    # turn into dict to be able to search "in" and then also for jsonStrFrmttd
    ocResponse_dict = ocResponse_doc.to_dict()
    print("    aa_signalID: ", ocResponse_doc.get('aa_signalID'    )) if 'aa_signalID'     in ocResponse_dict else print("'aa_signalID'     not found") 
    print("    aa_comingFrom : ", ocResponse_doc.get('aa_comingFrom'  )) if 'aa_comingFrom'   in ocResponse_dict else print("'aa_comingFrom'   not found") 
    print("    aa_spacetimeUTC: ", ocResponse_doc.get('aa_spacetimeUTC')) if 'aa_spacetimeUTC' in ocResponse_dict else print("'aa_spacetimeUTC' not found") 
    print("    clientOrderId: ", ocResponse_doc.get("clientOrderId")) 

    print("    datetime : ", ocResponse_doc.get("datetime")) 
    print("    type : ", ocResponse_doc.get("type")) 
    print("    id: ", ocResponse_doc.get("id")) 
    print("    status: ", ocResponse_doc.get("status")) 
    print("    ordStatus: ", ocResponse_doc.get("info").get("ordStatus")) 
    print(" ")
    # ocResponse_jsonStrFrmttd = json.dumps(ocResponse_dict, indent = 4, sort_keys=True)
    # print(ocResponse_jsonStrFrmttd)
    counter +=1