# this displays all the alerts (coin,side) for one
# orderDicts document (yymmss_hhmm)
from google.cloud import firestore

db = firestore.Client()

document_id = '250119_0950'
doc_ref = db.collection('orderDicts').document(document_id)
orderDict = doc_ref.get().to_dict()['data']

counter = 0
for order in orderDict:
    tv_side = order["side"]
    coin    = order["coin"]    
    # print(tv_side, coin)
    # for tv watchlist
    print(f'{counter},{coin},{tv_side}')
    counter += 1
    