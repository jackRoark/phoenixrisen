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
.limit(2) \
.get()

counter = 1
counterB = 1
for status_doc in status_documents:  

    # turn document snapshot into dict:
    status_dict   = status_doc.to_dict()
    json_statuses = json.dumps(status_dict, indent = 4, sort_keys=True, default=str) # see SO 11875770

    
    if 'openPosition' in json_statuses:

        # print(counter, json_statuses)
        print(counter, '/', counterB, status_dict.get('originalSignalID'))
        counterB +=1
    else:
        print("didn't have it")
        print(counter, '/', counterB, status_dict.get('originalSignalID'))

    counter +=1


print(f'{counterB-1}/{counter-1}  counterB/counter')
print("^^^^^^^^^^^^^^^^^^^^^^^^^^^", __file__, "^^^^^^^^^^^^^^^^^^^^^^^^^^^")


