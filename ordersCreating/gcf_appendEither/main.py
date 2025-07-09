# $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
# main.py in gcf_appendEither
# $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
from google.cloud import firestore
db = firestore.Client()
import json 

def fn_appendEither(request):
    print(f"$$--appendEither::Request Data: {request}") # debug
    try:
        dict_data = json.loads(request.data.decode())
        
        # docRefPath = 'orderDictsP/240418_0007p'
        docRefPath = dict_data.get('docRefPath')
        docRef_fix = db.document(docRefPath)
        
        # dict_new   = {'side': 'long', 'coin': 'TUSDT', tp..., close...}
        dict_new   = dict_data.get('dict_new')
        
        transaction = db.transaction()

        @firestore.transactional
        def update_in_transaction(txn, docRef, dictNew):
            # Append to list (creates the list if it doesn't exist)
            txn.set(docRef, {'data': firestore.ArrayUnion([dictNew])}, merge=True)

        update_in_transaction(transaction, docRef_fix, dict_new)
        
        print(f"$$--appendEither::Transaction succeeded: {dict_new} appended to {docRefPath}")

    except Exception as e:
        print(f"$$--appendEither::Transaction failed1 e: {e}")
        # print(f"$$--appendEither::Transaction failed2::dict_data::{dict_data}")
        # ^^^ can't print dict_data if it fucked up in the first place
        print(f"$$--appendEither::Transaction failed2 request: {request}") # debug

    return 'fn_appendEither returned'
