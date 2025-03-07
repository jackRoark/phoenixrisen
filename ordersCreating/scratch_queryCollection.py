# this displays all the orderDicts documents, yymmss_hhmm,
# where each contains the alerts (coin,side)
DEP, see D:\_\gitRepos\phoenixRisen\ordersCreating\scratch_collectionsOrderDicts.py
from google.cloud import firestore

db = firestore.Client()

orderDocuments = db.collection('orderDicts').list_documents()
# print(orderDocuments)

for orderDocument in orderDocuments:
    print(orderDocument.id)

    doc_ref = db.collection('orderDicts').document(orderDocument)
# this_ordersDict = doc_ref.get().to_dict()
# list_ordersDict = this_ordersDict['data']
# print(list_ordersDict)
