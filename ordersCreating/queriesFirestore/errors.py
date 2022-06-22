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
filterHour  = False
for error_doc in error_documents:

    error_dict = error_doc.to_dict()

    error_json = json.dumps(error_dict, indent = 4, sort_keys=True, default=str) 
        # default=str
        # If specified, default should be a function that gets called for objects that can’t 
        # otherwise be serialized. It should return a JSON encodable version of the object or 
        # raise a TypeError. If not specified, TypeError is raised.

    # genius
    # set filter to true if you want to see only when first a matches second a
    if filterHour:
        a = error_dict.get("signalID")[:-2]
    else:
        a = "BNB_240326-23" #same and nothing
    if a == "BNB_240326-23":


        # if '_LIQ' in error_dict.get('errorMessage'):
        if '11074' in error_dict.get('errorMessage'):

            print(error_doc.id)
            print(counter, error_json)


    counter +=1

