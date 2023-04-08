
import datetime, time
timeStart = datetime.datetime.utcnow()
print("start", timeStart, flush=True)

import firebase_admin
from firebase_admin import credentials
from firebase_admin import firestore

# Use the application default credentials
cred = credentials.ApplicationDefault()
firebase_admin.initialize_app({
  'projectId': 'pid--firestore-v2',
})
db = firestore.client()

doc_ref = db.collection(u'users').document(u'alovelace')
doc_ref.set({
    u'first': u'Ada',
    u'last': u'Lovelace',
    u'born': 1815
})


print("timeStart", timeStart)
print("time__End", datetime.datetime.utcnow())
