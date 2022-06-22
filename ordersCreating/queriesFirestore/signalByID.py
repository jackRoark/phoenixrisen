import firebase_admin, json
from firebase_admin import credentials
from firebase_admin import firestore
cred = credentials.Certificate('D:/_/gitRepos/phoenixRisen/ordersCreating/keysFirestore/pid--mothers-day-firebase-adminsdk-kzuf4-26b1009db0.json')
firebase_admin.initialize_app(cred)
db = firestore.client()
import json
# ~~~~~~~~
print(__file__)


thisSignal = "ASTR_240622-0316"
signals = db.collection("signals").document(thisSignal) \
    .get()

signal_dict = signals.to_dict()

jsonString = json.dumps(signal_dict, indent=4, sort_keys=False)

print(thisSignal, jsonString)
# for signal in signals:  
#     print(f'{signal.id}  \n'            
#        f'    upper: {signal.get("bandUpper")}\n'
#        f'    close: {signal.get("close")}\n'
#        f'    lower: {signal.get("bandLower")}\n'
#        f'    m_sr : {signal.get("m_sr")}\n'
#        f'    ticker : {signal.get("ticker")}\n'
#         )

        
