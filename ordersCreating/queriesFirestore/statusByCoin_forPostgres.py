''' from statusByCoin for klineLoop__execute_values.py
moved to fn_firestoreInsert:
# for postgres tb_ohlcv
def fn_listOfCoins(returnThisMany=129):
see also: getLiveCoinsListPhemex.py and fn_thisSideOpen in fn_firestoreInsert.py
'''
import firebase_admin, json
from firebase_admin import credentials
from firebase_admin import firestore
cred = credentials.Certificate('D:/_/gitRepos/phoenixRisen/ordersCreating/keysFirestore/pid--mothers-day-firebase-adminsdk-kzuf4-26b1009db0.json')
firebase_admin.initialize_app(cred)
db = firestore.client()


status_documents = db.collection("status") \
.order_by('serverTimestamp', direction=firestore.Query.DESCENDING) \
.limit(150) \
.get()

list_coinsForPostgres = []
cutThisManyFromTheBack = 4

for status_doc in status_documents:  

    # turn document snapshot into dict:
    status_dict   = status_doc.to_dict()
    json_statuses = json.dumps(status_dict, indent = 4, sort_keys=True, default=str) # see SO 11875770
    this_coin        = status_doc.id
    list_coinsForPostgres.append(this_coin)

print(len(list_coinsForPostgres[:-cutThisManyFromTheBack]))
print(list_coinsForPostgres[:-cutThisManyFromTheBack])
# ^^^ removed last 4: 'tomo', 'LUNA', 'BUB', 'dunnoYet'

