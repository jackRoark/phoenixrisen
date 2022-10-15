# all the responses from the "ordersCreated" collection
import json
import pandas as pd
pd.set_option('display.max_columns', 500)
pd.set_option('display.width', 1000)
import firebase_admin, json
from firebase_admin import credentials
from firebase_admin import firestore
cred = credentials.Certificate('D:/_/gitRepos/phoenixRisen/ordersCreating/keysFirestore/pid--mothers-day-firebase-adminsdk-kzuf4-26b1009db0.json')
firebase_admin.initialize_app(cred)
db = firestore.client()

print(__file__)

thisCoin = "dot"
thisSymbol = thisCoin.upper() + "USD"

# orderBy aa_ returns only aa_
ocResponses_docs = db.collection("ordersCreated") \
        .order_by('aa_spacetimeUTC', direction=firestore.Query.DESCENDING) \
        .where('info.symbol', '==', thisSymbol) \
        .limit(8) \
        .get()

df = pd.DataFrame(columns=[
    'aa_signalID',   
    'aa_comingFrom', 
    'aa_spacetimeUTC',
    'orderType',     
    'ordStatus',     
    'status',        
    'side',          
    'type',          
    'price',         
    'id',            
    'docID'  
    ])

counter = 1 #supposed to be 0 but...
for ocResponse_doc in ocResponses_docs:
    ocResponse_dict = ocResponse_doc.to_dict()
    df.loc[counter] = [
        ocResponse_dict.get('aa_signalID'    ),
        ocResponse_dict.get('aa_comingFrom'  ),
        ocResponse_dict.get('aa_spacetimeUTC'),
        ocResponse_dict['info'].get('orderType'),
        ocResponse_dict['info'].get('ordStatus'),
        ocResponse_dict.get('status'),
        ocResponse_dict.get('side'), 
        ocResponse_dict.get('type'), 
        ocResponse_dict.get('price'),
        ocResponse_dict.get('id'),
        ocResponse_doc.id
    ]
    counter +=1

print(df)
