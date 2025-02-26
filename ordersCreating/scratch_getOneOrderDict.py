# this displays all the alerts (coin,side) for one
# orderDicts document (yymmss_hhmm)
from google.cloud import firestore

db = firestore.Client()

document_id = 'prefered'
doc_ref = db.collection('preferedAvoid').document(document_id)
list_orderDicts = doc_ref.get().to_dict()['coins_prefered']
print(list_orderDicts);quit()
counter = 0
for order in orderDict:
    tv_side = order["side"]
    coin    = order["coin"]    
    # print(tv_side, coin)
    # for tv watchlist
    print(f'{counter},{coin},{tv_side}')
    counter += 1
    
dict_prefered = {'coins_prefered': ['apple', 'banana', 'orange']}
dict_avoid    = {'coins_avoid': ['kiwi', 'apricot']}
