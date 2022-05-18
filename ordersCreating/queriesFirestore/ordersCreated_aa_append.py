# all the responses from the "ordersCreated" collection
import json
import pandas as pd
import firebase_admin
from firebase_admin import credentials
from firebase_admin import firestore
cred = credentials.Certificate('D:/_/gitRepos/phoenixRisen/ordersCreating/keysFirestore/pid--mothers-day-firebase-adminsdk-kzuf4-26b1009db0.json')
firebase_admin.initialize_app(cred)
db = firestore.client()

print(__file__)

# orderBy aa_ returns only aa_
ocResponses_docs = db.collection("ordersCreated") \
    .order_by('aa_spacetimeUTC', direction=firestore.Query.DESCENDING) \
    .limit(3) \
    .get()

counter = 1
####################################################
# this is for another day Merge, Join, Append, Concat
#########################################
df = pd.DataFrame(columns=[
    'aa_signalID',   
    'aa_comingFrom', 
    'aa_spacetimeUTC'
    'orderType',     
    'ordStatus',     
    'status',        
    'side',          
    'type',          
    'price',         
    'id',            
    'docID'  
    ])
for ocResponse_doc in ocResponses_docs:
    print(counter,)

    ocResponse_dict = ocResponse_doc.to_dict()

    thisDict = {
        'aa_signalID':     ocResponse_dict.get('aa_signalID'    ),
        'aa_comingFrom':   ocResponse_dict.get('aa_comingFrom'  ),
        'aa_spacetimeUTC': ocResponse_dict.get('aa_spacetimeUTC'),
        'orderType':       ocResponse_dict['info'].get('orderType'),
        'ordStatus':       ocResponse_dict['info'].get('ordStatus'),
        'status':          ocResponse_dict.get('status'),
        'side':            ocResponse_dict.get('side'), 
        'type':            ocResponse_dict.get('type'), 
        'price':           ocResponse_dict.get('price'),
        'id':              ocResponse_dict.get('id'),
        'docID':          ocResponse_doc.id
    }
    print(thisDict)
    df.append(thisDict, ignore_index=True)

    counter +=1

print(df)

     