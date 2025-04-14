from google.cloud import firestore
db = firestore.Client()
import re

orderDocuments = db.collection('orderDicts').list_documents()
list_orderDocs = list(orderDocuments)
pattern = re.compile(r"1$")        # Matches strings ending with '1'
pattern = re.compile(r"[a-zA-Z]")  # Matches any alphabetic character

count = 0
for doc_ref in list_orderDocs: # was orderDocuments
    thisID = str(doc_ref.id)
    if pattern.search(thisID):
        docToDelete = str(doc_ref.id)
        print(docToDelete)
        count += 1
print(f'count::{count}')
# finding all non-official spaceTimes