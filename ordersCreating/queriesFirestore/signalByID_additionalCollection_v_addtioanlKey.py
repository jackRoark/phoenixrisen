import firebase_admin, json
from firebase_admin import credentials
from firebase_admin import firestore
cred = credentials.Certificate('D:/_/gitRepos/phoenixRisen/ordersCreating/keysFirestore/pid--mothers-day-firebase-adminsdk-kzuf4-26b1009db0.json')
firebase_admin.initialize_app(cred)
db = firestore.client()
import json
# ~~~~~~~~
print(__file__)


signals = db.collection("signals") \
     .document(".u100JASMYUSD_240326-2346") \
     .collection("collectionID_tvRecomm") \
     .get()

print(type(signals))

# signal_dict = signals.to_dict()

# jsonString = json.dumps(signal_dict, indent=4, sort_keys=True)

# print(signal_dict)

for signal in signals:  
    # print(f'{signal.id}  \n'            
    #    f'    upper: {signal.get("bandUpper")}\n'x
    #    f'    close: {signal.get("close")}\n'
    #    f'    lower: {signal.get("bandLower")}\n'
    #    f'    m_sr : {signal.get("m_sr")}\n'
    #    f'    ticker : {signal.get("ticker")}\n'
    #    f'    ticker : {signal.get("ticker")}\n'
    #     )\
    print(signal.to_dict())


        
print("--------------------------------")



thisSignal = db.collection("signals") \
     .document(".u100JASMYUSD_240326-2346") \
     .get()
print(type(thisSignal))


dict_thisSignal = thisSignal.to_dict()
jsonString_thisSignal = json.dumps(dict_thisSignal, indent=4, sort_keys=True)
print(jsonString_thisSignal)

if dict_thisSignal.get("field_tvRe2comm") is not None:
    print(dict_thisSignal.get("field_tvRecomm").get('fn_one'))
else:
    print(f'field_tvRecomm was: {dict_thisSignal.get("field_tvRe2comm")}')

see jupyter:add json nest