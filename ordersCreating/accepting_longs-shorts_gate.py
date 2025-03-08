# set gate on main from home
from google.cloud import firestore
db = firestore.Client()

b_acceptingLong  = True
b_acceptingShort = True
boolean_ref = db.collection('booleans').document('acceptingLongsShorts')
boolean_ref.set({'acceptingLong': b_acceptingLong, 'acceptingShort': b_acceptingShort}, merge=True)
