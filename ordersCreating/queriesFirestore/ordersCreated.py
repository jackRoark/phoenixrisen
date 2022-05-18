# all the responses from the "ordersCreated" collection

import firebase_admin, json
from firebase_admin import credentials
from firebase_admin import firestore
cred = credentials.Certificate('D:/_/gitRepos/phoenixRisen/ordersCreating/keysFirestore/pid--mothers-day-firebase-adminsdk-kzuf4-26b1009db0.json')
firebase_admin.initialize_app(cred)
db = firestore.client()

print(__file__)

ocResponse_docs = db.collection("ordersCreated") \
        .order_by('aa_spacetimeUTC', direction=firestore.Query.DESCENDING) \
        .limit(200) \
        .get()

counter = 1
for ocResponse_doc in ocResponse_docs:
    # print(conter, ocResponse.id)
    # print("    ", ocResponse.get("clientOrderId")) 
    # print("    ", ocResponse.get("side"), ocResponse.get("type"), ocResponse.get("price")) 
    # print("    ", ocResponse.get("id")) 
    # print("    ", ocResponse.get("status"), "phemex:", ocResponse.get("info").get("ordStatus")) 
    
    # theJson = ocResponse.to_dict()
    # print("    ", ocResponse.get('aa_sitgnalID'    )) if 'aa_signalID'     in theJson else print("'aa_signalID'     not found") 
    # print("    ", ocResponse.get('aa_comingFrom'  )) if 'aa_comingFrom'   in theJson else print("'aa_comingFrom'   not found") 
    # print("    ", ocResponse.get('aa_spacetimeUTC')) if 'aa_spacetimeUTC' in theJson else print("'aa_spacetimeUTC' not found") 

    # if you convert to dict, then you don't have to worry about whether the field exists
    ocResponse_dict = ocResponse_doc.to_dict()

    if ocResponse_dict.get('aa_comingFrom'  ) == "scnd_orderDetails_e":
        print("    ", ocResponse_dict.get("clientOrderId")) 
        print("    ", ocResponse_dict.get("side"), ocResponse_dict.get("type"), ocResponse_dict.get("price")) 
        print("    ", ocResponse_dict.get("id")) 
        print("    ", ocResponse_dict.get("status"), "phemex:", ocResponse_dict["info"].get("ordStatus")) 
        
        print("    ", ocResponse_dict.get('aa_signalID'    ))
        print("    ", ocResponse_dict.get('aa_comingFrom'  ))
        print("    ", ocResponse_dict.get('aa_spacetimeUTC'))



        print(" ")
    counter +=1

