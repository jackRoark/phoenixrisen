
from google.cloud import firestore
db = firestore.Client()

timeName = '250331_0531' 

counter_ref = db.collection('counters').document(timeName)
counter_ref.set({'count': firestore.Increment(1)}, merge=True)
count = counter_ref.get().to_dict()['count']
print(count)