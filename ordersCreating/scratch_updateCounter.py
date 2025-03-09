# reset counter to 6 (just before) 7 for text (the next one will trigger)

from google.cloud import firestore
db = firestore.Client()

timeName = '250225_1615' # ||||||||||||||||||||||||||||||||||||

# counter increment for this list
counter_ref = db.collection('counters').document(timeName)
# counter_ref.set({'count': firestore.Increment(1)}, merge=True)

# set counter backc to 6--------------------------------------------------------
counter_ref.set({'count': 6}, merge=True)

# set list   backc to 6--------------------------------------------------------
list_doc_ref_orderDicts = db.collection('orderDicts').document(timeName).get().to_dict()['data']
list_doc_ref_orderDicts6 = list_doc_ref_orderDicts[:6] 
print('\nlist_doc_ref_orderDicts6:::', 'len:::', len(list_doc_ref_orderDicts6))

# Update the Firestore document with the trimmed list
# set list backc to 6-----------------------------------------------------------
db.collection('orderDicts').document(timeName).set({'data': list_doc_ref_orderDicts6}, merge=True)