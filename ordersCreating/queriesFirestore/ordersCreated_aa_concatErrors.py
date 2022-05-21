# all the responses from the "ordersCreated" collection
import json
# import sys
# print(sys.version)
# quit() 
import pandas as pd
pd.set_option('display.max_rows', 1001)
pd.set_option('display.max_columns', 500)
pd.set_option('display.width', 1000)
import firebase_admin
from firebase_admin import credentials
from firebase_admin import firestore
cred = credentials.Certificate('D:/_/gitRepos/phoenixRisen/ordersCreating/keysFirestore/pid--mothers-day-firebase-adminsdk-kzuf4-26b1009db0.json')
firebase_admin.initialize_app(cred)
db = firestore.client()

print(__file__)

# orderBy aa_ returns only docs with aa_
ocResponses_docs = db.collection("ordersCreated") \
    .order_by('aa_spacetimeUTC', direction=firestore.Query.DESCENDING) \
    .limit(20) \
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
dfe = pd.DataFrame(columns=[
    'comingFrom',
    'serverTimestamp',
    'signalID'
    ])

counter = 1 #supposed to be 0 but...
filter = False
for ocResponse_doc in ocResponses_docs:
    ocResponse_dict = ocResponse_doc.to_dict()

    # genius
    if filter:
        a = ocResponse_dict.get('aa_comingFrom')
    else:
        a = "scnd_orderDetails_e" #same and nothing
    if a == "scnd_orderDetails_e":  


        # create a row for each iteration of the responses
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

        # create a 
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%



abort, you gotta do  
    signal  
        OCs + errors
        concat  
        sort and display

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%




















        counter +=1

print(df)

