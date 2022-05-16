import firebase_admin, json
from firebase_admin import credentials
from firebase_admin import firestore
cred = credentials.Certificate('D:/_/gitRepos/phoenixRisen/ordersCreating/keysFirestore/pid--mothers-day-firebase-adminsdk-kzuf4-26b1009db0.json')
firebase_admin.initialize_app(cred)
db = firestore.client()
# ~~~~~~~~
print(__file__)


error_documents = db.collection("errors") \
    .order_by('serverTimestamp', direction=firestore.Query.DESCENDING) \
    .limit(50) \
    .get()

counter = 1
for error_doc in error_documents:

    error_dict = error_doc.to_dict()

    error_json = json.dumps(error_dict, indent = 4, sort_keys=True, default=str) 
    print(error_doc.id)
    print(counter, error_json)

    counter +=1

# //long clean xxx
# //long dirty xxx
# //short clean 
# //short dirty