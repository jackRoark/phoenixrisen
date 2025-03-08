# this displays all the alerts (coin,side) for one
# orderDicts document (yymmss_hhmm)
DEP, see D:\_\gitRepos\phoenixRisen\ordersCreating\scratch_collectionsOrderDicts.py
from google.cloud import firestore

db = firestore.Client()

list_doc_ref_counters   = db.collection('counters').document('250225_1615').get().to_dict()['count']
list_doc_ref_orderDicts = db.collection('orderDicts').document('250225_1615').get().to_dict()['data']
list_doc_ref_prefered   = db.collection('preferedAvoid').document('prefered').get().to_dict()['coins_prefered']
list_doc_ref_avoid      = db.collection('preferedAvoid').document('avoid').get().to_dict()['coins_avoid']

# list_orderDicts = doc_ref_prefered.get().to_dict()['coins_prefered']

print('list_doc_ref_counters  :::', list_doc_ref_counters  )
print('list_doc_ref_orderDicts:::', 'len::', len(list_doc_ref_orderDicts), list_doc_ref_orderDicts)
print('list_doc_ref_prefered  :::', list_doc_ref_prefered  )
print('list_doc_ref_avoid     :::', list_doc_ref_avoid     )
quit()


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
