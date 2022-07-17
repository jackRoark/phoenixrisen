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
.limit(300) \
.get()

counter = 1
for status_doc in status_documents:  

    # turn document snapshot into dict:
    status_dict = status_doc.to_dict()

    # # print unformatted...:
    # print(status_dict)
    
    # ...or formatted
    json_statuses = json.dumps(status_dict, indent = 4, sort_keys=True, default=str) 
    print(counter, status_doc.id, json_statuses)
    longIsOpen = status_dict.get('longIsOpen')

    # testing if capitalization matters
    # if longIsOpen:
    #     print(f'longIsOpen is true: {longIsOpen}')
    # elif not longIsOpen:
    #     print(f'longIsOpen is false/none: {longIsOpen}')
    # else:
    #     print(f'longIsOpen is ?: {longIsOpen}')

    counter +=1





print("^^^^^^^^^^^^^^^^^^^^^^^^^^^", __file__, "^^^^^^^^^^^^^^^^^^^^^^^^^^^")


