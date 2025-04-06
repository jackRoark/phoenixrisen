from google.cloud import firestore
db = firestore.Client()
import re

orderDocuments = db.collection('orderDicts').list_documents()
list_orderDocs = list(orderDocuments)
pattern = re.compile(r"0$")  # Matches strings ending with '1'

for doc_ref in list_orderDocs: # was orderDocuments
    thisID = str(doc_ref.id)
    if not pattern.search(thisID):
        docToDelete = str(doc_ref.id)
        print(docToDelete)

# finding all non-official spaceTimes