from google.cloud import firestore
db = firestore.Client()
doc_ref = db.collection('orderDictsP').document('240418_0007p')
doc = doc_ref.get()
if doc.exists:
    print(doc.to_dict())
    doc_data = doc.to_dict()
else:
    print("Document does not exist")
    

list_orderDicts    = doc_data['data']
dict_lastOrderDict = list_orderDicts[-1]
list_lastOrderDict = [dict_lastOrderDict]

print(f'''
list_orderDicts   ::{list_orderDicts   }
dict_lastOrderDict::{dict_lastOrderDict}
list_lastOrderDict::{list_lastOrderDict}

`''')