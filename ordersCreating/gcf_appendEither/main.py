# $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
# main.py in gcf_appendEither
# $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
from google.cloud import firestore
db = firestore.Client()

def fn_appendEither(request):
    try:

        jsonFrom_alertReceive = request.get_json()  
        docRefPath = jsonFrom_alertReceive.get("docRefPath")
        docRef     = db.document(docRefPath)
        dict_new   = jsonFrom_alertReceive.get("dict_new")  

        transaction = db.transaction()

        @firestore.transactional
        def update_in_transaction(txn, docRef, dict_new):
            # Append to list (creates the list if it doesn't exist)
            txn.set(docRef, {'data': firestore.ArrayUnion([dict_new])}, merge=True)

        update_in_transaction(transaction, docRef, dict_new)
        
        print(f"$$2 Transaction succeeded: {dict_new} appended to {docRefPath}")

    except Exception as e:
        print(f"$$2 Transaction failed1: {e}")