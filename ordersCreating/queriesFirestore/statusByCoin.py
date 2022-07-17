import firebase_admin, json
from firebase_admin import credentials
from firebase_admin import firestore
cred = credentials.Certificate('D:/_/gitRepos/phoenixRisen/ordersCreating/keysFirestore/pid--mothers-day-firebase-adminsdk-kzuf4-26b1009db0.json')
firebase_admin.initialize_app(cred)
db = firestore.client()
# ~~~~~~~~
print(__file__)


status_documents = db.collection("status") \
.order_by('serverTimestamp', direction=firestore.Query.DESCENDING) \
.limit(20000) \
.get()

# |||||||||||||||||||||||||||||||||||
thisCoin = 'knc'

counter = 1
for status_doc in status_documents:  

    # turn document snapshot into dict:
    status_dict   = status_doc.to_dict()
    json_statuses = json.dumps(status_dict, indent = 4, sort_keys=True, default=str) # see SO 11875770

    
    # BY COIN``````````````````````````````````````````
    if thisCoin.upper() in status_doc.id:

    # BY CROSS21200````````````````````````````````````
    # if status_dict.get('cross21200'):

    # # BY order created`````````````````````````````````
    # if (not status_dict.get('cross21200') 
    #     and 
    #         (
    #              status_dict.get('longIsOpen')
    #             and 
    #             not status_dict.get('shortIsOpen')
    #         )
    #     ):

        print(counter, status_doc.id,json_statuses)


    counter +=1





print("^^^^^^^^^^^^^^^^^^^^^^^^^^^", __file__, "^^^^^^^^^^^^^^^^^^^^^^^^^^^")


