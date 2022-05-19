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
    .limit(100) \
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
    'docID', 
    'errorMessage',
    'errorTimestamp'


    ])

counter = 1 #supposed to be 0 but...
filter = False

# order response --------------------------------------------------------------------
for ocResponse_doc in ocResponses_docs:
    ocResponse_dict = ocResponse_doc.to_dict()

    # genius
    if filter:
        a = ocResponse_dict.get('aa_comingFrom')
    else:
        a = "scnd_orderDetails_e" #same and nothing
    if a == "scnd_orderDetails_e":     


        thisComingFrom = ocResponse_dict.get('aa_comingFrom') + "_ERROR"
        thissignalID   = ocResponse_dict.get('aa_signalID')

        # get error for this comingFrom and signalID-->THERE'S NOT GONNA BE AN ERROR WITH THIS COMINGFROM BECAUSE THIS COMINGFROM MADE IT AND DIDN'T GENERATE AND ERROR
        #         .where('comingFrom', '==', thisComingFrom) \

        ocErrors_docs = db.collection("errors") \
                .where('signalID'  , '==', thissignalID) \
                .limit(3) \
                .get()

        # errorMessage   = "dunnoYet"
        # errorTimestamp = "dunnoYet"
        # ocError_dict   = "dunnoYet"

        # error for this signalID to add to this df----------------------------------
        for ocError_doc in ocErrors_docs:
            ocError_dict = ocError_doc.to_dict()

            errorMessage   = ocError_doc.get('errorMessage'),
            errorTimestamp = ocError_doc.get('serverTimestamp')
        # print(ocError_dict)
        # print(thisComingFrom)
        # print(thissignalID)

        df.loc[counter] = [
            ocResponse_dict.get('aa_signalID'    ),
            thisComingFrom,
            ocResponse_dict.get('aa_spacetimeUTC'),
            ocResponse_dict['info'].get('orderType'),
            ocResponse_dict['info'].get('ordStatus'),
            ocResponse_dict.get('status'),
            ocResponse_dict.get('side'), 
            ocResponse_dict.get('type'), 
            ocResponse_dict.get('price'),
            ocResponse_dict.get('id'),
            ocResponse_doc.id, 
            errorMessage,
            errorTimestamp

        ]



        counter +=1

print(df)

