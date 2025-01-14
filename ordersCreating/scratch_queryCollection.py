from google.cloud import firestore

db = firestore.Client()

orderDocuments = db.collection('hourly_data').list_documents()
print(orderDocuments)

for orderDocument in orderDocuments:
    print(orderDocument.id)
