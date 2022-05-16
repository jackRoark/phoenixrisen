# all the responses from the "ordersCreated" collection

import firebase_admin, json
from firebase_admin import credentials
from firebase_admin import firestore
cred = credentials.Certificate('D:/_/gitRepos/phoenixRisen/ordersCreating/keysFirestore/pid--mothers-day-firebase-adminsdk-kzuf4-26b1009db0.json')
firebase_admin.initialize_app(cred)
db = firestore.client()

print(__file__)

# orderBy aa_ returns only aa_
ocResponses_docs = db.collection("ordersCreated") \
        .order_by('aa_spacetimeUTC', direction=firestore.Query.DESCENDING) \
        .limit(50) \
        .get()

counter = 1
for ocResponse_doc in ocResponses_docs:
    print(counter, ocResponse_doc.id)
    # print("    ", ocResponse.get("clientOrderId")) 
    # print("    ", ocResponse.get("side"), ocResponse.get("type"), ocResponse.get("price")) 
    # print("    ", ocResponse.get("id")) 
    # print("    ", ocResponse.get("status"), "phemex:", ocResponse.get("info").get("ordStatus")) 
    
    ocResponse_dict = ocResponse_doc.to_dict()
    print("    ", ocResponse_dict.get('aa_signalID'    ))# if 'aa_signalID'     in theJson else print("'aa_signalID'     not found") 
    print("    ", ocResponse_dict.get('aa_comingFrom'  ))# if 'aa_comingFrom'   in theJson else print("'aa_comingFrom'   not found") 
    print("    ", ocResponse_dict.get('aa_spacetimeUTC'))# if 'aa_spacetimeUTC' in theJson else print("'aa_spacetimeUTC' not found") 

    print("    ", ocResponse_dict.get("side")) 


    print("    ", ocResponse_dict.get("side"), ocResponse_dict.get("type"), ocResponse_dict.get("price")) 
    print("    ", ocResponse_dict.get("id")) 
    print("    ", ocResponse_dict.get("status"))
    # doesn't exist in rAgKlCVYX0Kr13yTXgmm
    print("     phemex:", ocResponse_dict["info"].get("ordStatus"))  if 'info' in ocResponse_dict else print("     'info' not found") 

    # print(json.dumps(ocResponse_dict, indent=4, sort_keys=True))
    # print(" ")
    counter +=1
